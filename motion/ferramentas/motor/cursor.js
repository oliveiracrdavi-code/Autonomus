// Motor ÓRBITA · cursor.js: cursor de mão (apontando / agarrando) desenhado proceduralmente, porta direta do kit do dono (FONTE-008).
// macOS-style cursors drawn procedurally (pointing hand / grab hand), 32-unit box.
// The outline is built as a union: every sub-shape is stroked black first, then all are filled white,
// so only the outer contour keeps its black edge.
function capsule(p, x0, y0, x1, y1, r) { // rounded segment
  const a = Math.atan2(y1 - y0, x1 - x0);
  p.moveTo(x0 + r * Math.cos(a + Math.PI / 2), y0 + r * Math.sin(a + Math.PI / 2));
  p.arc(x0, y0, r, a + Math.PI / 2, a + 3 * Math.PI / 2);
  p.arc(x1, y1, r, a - Math.PI / 2, a + Math.PI / 2);
  p.closePath();
}
function pointShapes(Path2D) {
  const s = [];
  let p = new Path2D(); capsule(p, 12.6, 3.2, 12.9, 17, 2.05); s.push(p);            // index finger
  p = new Path2D(); capsule(p, 16.9, 11.4, 16.9, 18, 2.05); s.push(p);              // middle (curled)
  p = new Path2D(); capsule(p, 20.9, 12.2, 20.9, 18, 1.95); s.push(p);              // ring
  p = new Path2D(); capsule(p, 24.5, 13.9, 24.3, 20, 1.8); s.push(p);               // little
  p = new Path2D(); capsule(p, 3.8, 15.4, 10.8, 22.8, 2.1); s.push(p);              // thumb (down-left)
  p = new Path2D();                                                                   // palm
  p.moveTo(10.4, 16.5); p.lineTo(26.4, 15.5); p.lineTo(26.4, 22); p.quadraticCurveTo(26.2, 25.5, 23.6, 27.6);
  p.lineTo(23.4, 29.8); p.lineTo(14.6, 29.8); p.lineTo(14.2, 27.8); p.quadraticCurveTo(11.4, 25.6, 9.6, 22.8); p.closePath(); s.push(p);
  return s;
}
function grabShapes(Path2D) {
  const s = [];
  let p = new Path2D(); capsule(p, 11, 11.2, 11, 17, 2.05); s.push(p);
  p = new Path2D(); capsule(p, 15, 10.2, 15, 16, 2.05); s.push(p);
  p = new Path2D(); capsule(p, 19, 10.6, 19, 16, 2.05); s.push(p);
  p = new Path2D(); capsule(p, 23, 12.2, 23, 18, 2.0); s.push(p);
  p = new Path2D(); capsule(p, 6.6, 18.2, 10.8, 22.4, 2.1); s.push(p);
  p = new Path2D(); p.moveTo(9, 14.5); p.lineTo(25, 15); p.lineTo(25, 21.5); p.quadraticCurveTo(24.8, 25.4, 22.2, 27.4);
  p.lineTo(22, 29.6); p.lineTo(13.4, 29.6); p.lineTo(13, 27.6); p.quadraticCurveTo(10, 25.4, 9, 22); p.closePath(); s.push(p);
  return s;
}
const cache = {};
function cursor(ctx, L, kind, x, y, size, rot = 0, alpha = 1, o = {}) {
  if (!cache[kind]) cache[kind] = kind === 'grab' ? grabShapes(L.Path2D) : pointShapes(L.Path2D);
  const sh = cache[kind], k = size / 32;
  ctx.save(); ctx.globalAlpha *= alpha; ctx.translate(x, y); ctx.rotate(rot); ctx.scale(k, k); ctx.translate(-16, -16);
  ctx.lineJoin = 'round'; ctx.lineCap = 'round';
  const lw = o.lw ?? 1.15;
  // soft drop shadow of the whole silhouette
  ctx.save(); ctx.shadowColor = o.shadow ?? 'rgba(0,0,0,0.42)'; ctx.shadowBlur = (o.sb ?? 2.2) * k; ctx.shadowOffsetX = (o.sx ?? 0.6) * k; ctx.shadowOffsetY = (o.sy ?? 1.6) * k;
  ctx.fillStyle = '#111'; ctx.strokeStyle = '#111'; ctx.lineWidth = lw * 2;
  for (const p of sh) { ctx.stroke(p); ctx.fill(p); }
  ctx.restore();
  ctx.strokeStyle = o.ink ?? '#0d0d0d'; ctx.lineWidth = lw * 2; for (const p of sh) ctx.stroke(p);
  ctx.fillStyle = o.fill ?? '#ffffff'; for (const p of sh) ctx.fill(p);
  // creases between the curled fingers and the three palm lines
  ctx.strokeStyle = o.ink ?? '#0d0d0d'; ctx.lineWidth = lw * 0.7;
  ctx.beginPath();
  if (kind === 'grab') { for (const xx of [13, 17, 21]) { ctx.moveTo(xx, 13.6); ctx.lineTo(xx, 16.4); } }
  else { ctx.moveTo(14.95, 13.0); ctx.lineTo(14.95, 16.2); ctx.moveTo(18.95, 13.6); ctx.lineTo(18.95, 16.6); ctx.moveTo(22.7, 15.0); ctx.lineTo(22.7, 17.6); }
  ctx.stroke();
  ctx.lineWidth = lw * 1.05; ctx.beginPath();
  for (const [x0, y0, x1, y1] of (kind === 'grab' ? [[15.4, 20.4, 15.2, 25.2], [18.4, 20.4, 18.4, 25.2], [21.4, 20.4, 21.6, 25.2]] : [[16.4, 20.2, 16.0, 26.4], [19.3, 20.2, 19.0, 26.4], [22.2, 20.2, 22.0, 26.4]])) { ctx.moveTo(x0, y0); ctx.lineTo(x1, y1); }
  ctx.stroke();
  ctx.restore();
}
module.exports = { cursor };
