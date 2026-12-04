// ============================================================================
// MEANWHILE MAYANK (MM) REUSABLE MASTER TABLETOP ENGINE (engine.js)
// Modular, Data-Driven Canvas 2D Architecture for High-Retention Explainers
// Resolution: 1080x1920 (9:16 Vertical Shorts/Reels) • Deterministic window.render(t)
// 7-Layer Depth Stacking • Zero Camera Shake • Physics Gravity • Authentic Type
// ============================================================================

export class MMReelEngine {
  constructor(canvasId = 'stage', width = 1080, height = 1920) {
    this.canvas = document.getElementById(canvasId);
    this.ctx = this.canvas.getContext('2d');
    this.W = width;
    this.H = height;
    this.assets = {};
    this.scenes = [];
  }

  // --- MATH & EASING UTILITIES ---
  clamp(v, a = 0, b = 1) { return Math.max(a, Math.min(b, v)); }
  lerp(a, b, t) { return a + (b - a) * t; }
  seg(t, a, b) { return this.clamp((t - a) / (b - a)); }
  easeOutCubic(x) { return 1 - Math.pow(1 - this.clamp(x), 3); }
  smoothstep(u) { u = this.clamp(u); return 3 * u * u - 2 * u * u * u; }

  // Authentic Physical Gravity Bounce (drop -> impact -> rebound -> rest)
  gravityBounce(p) {
    p = this.clamp(p);
    if (p < 0.72) {
      return (p / 0.72) * (p / 0.72);
    } else if (p < 0.86) {
      const u = (p - 0.72) / 0.14;
      return 1.0 - Math.sin(u * Math.PI) * 0.08;
    } else {
      const u = (p - 0.86) / 0.14;
      return 1.0 - Math.sin(u * Math.PI) * 0.02;
    }
  }

  // --- LAYER 1: CARDBOARD TABLETOP BASE PLATE ---
  drawCardboardBackground() {
    const ctx = this.ctx;
    const { W, H } = this;

    // Warm Studio Amber Cardboard Gradient
    const grad = ctx.createLinearGradient(0, 0, 0, H);
    grad.addColorStop(0.0, '#422402');  // Deep warm brown top
    grad.addColorStop(0.18, '#875107'); // Amber
    grad.addColorStop(0.48, '#D9981A'); // Radiant warm golden yellow center
    grad.addColorStop(0.82, '#C98710'); // Rich mustard
    grad.addColorStop(1.0, '#5C3302');  // Bottom vignette
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, W, H);

    // Central Vertical Paper Crease Line
    const creaseX = W / 2 + 10;
    ctx.save();
    ctx.strokeStyle = 'rgba(40, 20, 0, 0.22)';
    ctx.lineWidth = 3.5;
    ctx.beginPath();
    ctx.moveTo(creaseX - 1.5, 0);
    ctx.lineTo(creaseX - 1.5, H);
    ctx.stroke();

    ctx.strokeStyle = 'rgba(255, 235, 190, 0.20)';
    ctx.lineWidth = 2.5;
    ctx.beginPath();
    ctx.moveTo(creaseX + 1.5, 0);
    ctx.lineTo(creaseX + 1.5, H);
    ctx.stroke();
    ctx.restore();

    // Notebook Binder Margin & 10 Punch Holes along Left Margin
    ctx.save();
    ctx.strokeStyle = 'rgba(60, 30, 5, 0.20)';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.moveTo(76, 0);
    ctx.lineTo(76, H);
    ctx.stroke();

    for (let y = 140; y < H; y += 180) {
      // Outer shadow
      ctx.beginPath();
      ctx.arc(38, y, 9, 0, Math.PI * 2);
      ctx.fillStyle = 'rgba(25, 12, 2, 0.55)';
      ctx.fill();
      // Inner hole
      ctx.beginPath();
      ctx.arc(38, y + 1.5, 7.5, 0, Math.PI * 2);
      ctx.fillStyle = '#170A02';
      ctx.fill();
      // Highlight rim
      ctx.beginPath();
      ctx.arc(38, y - 1, 8.5, 0, Math.PI * 2);
      ctx.strokeStyle = 'rgba(255, 240, 200, 0.25)';
      ctx.lineWidth = 1.5;
      ctx.stroke();
    }
    ctx.restore();
  }

  // --- LAYER 2: AUTHENTIC TOP-LEFT 2-LINE IMPACT TYPOGRAPHY ---
  drawTopLeftTypography(line1, line2, line2Color = '#FFE600') {
    const ctx = this.ctx;
    ctx.save();
    ctx.textAlign = 'left';
    ctx.textBaseline = 'top';

    const startX = 94; // Aligned inside binder margin
    let curY = 140;

    // Line 1: Pure White Bold Impact
    if (line1) {
      ctx.font = '900 68px ImpactFont, Impact, sans-serif';
      ctx.fillStyle = 'rgba(25, 12, 3, 0.45)';
      ctx.fillText(line1, startX + 2.5, curY + 3.0);
      ctx.fillStyle = '#FFFFFF';
      ctx.fillText(line1, startX, curY);
      curY += 76;
    }

    // Line 2: Warm Golden Yellow / Red Accent Line
    if (line2) {
      ctx.font = '900 72px ImpactFont, Impact, sans-serif';
      ctx.fillStyle = 'rgba(25, 12, 3, 0.50)';
      ctx.fillText(line2, startX + 2.5, curY + 3.0);
      ctx.fillStyle = line2Color;
      ctx.fillText(line2, startX, curY);
    }
    ctx.restore();
  }

  // --- LAYER 3: SPECIMEN / HERO PROP WITH GROUNDED SHADOW ---
  drawCutoutSpecimen(img, cx, cy, width, height, shadowDist, shadowBlur, shadowAlpha, scale = 1.0, rot = 0, compositeOp = 'source-over') {
    if (!img) return;
    const ctx = this.ctx;
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(rot);
    ctx.scale(scale, scale);

    if (compositeOp !== 'multiply') {
      // Natural contact drop shadow tracing cutout alpha silhouette
      ctx.save();
      ctx.shadowColor = `rgba(18, 9, 2, ${shadowAlpha * 0.85})`;
      ctx.shadowBlur = shadowBlur;
      ctx.shadowOffsetX = shadowDist * 0.35;
      ctx.shadowOffsetY = shadowDist * 0.75;
      ctx.drawImage(img, -width / 2, -height / 2, width, height);
      ctx.restore();
    }

    // Draw specimen image with optional composite operation (multiply for transparent belly/heart)
    ctx.save();
    if (compositeOp) {
      ctx.globalCompositeOperation = compositeOp;
    }
    ctx.drawImage(img, -width / 2, -height / 2, width, height);
    ctx.restore();

    ctx.restore();
  }

  // --- LAYER 4: 3D BRASS MAGNIFYING GLASS ---
  drawMagnifyingGlass(cx, cy, scale, rot, glintProgress = 0) {
    const ctx = this.ctx;
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(rot);
    ctx.scale(scale, scale);

    // Brass rim with soft natural cast shadow
    ctx.save();
    ctx.shadowColor = 'rgba(25, 12, 2, 0.45)';
    ctx.shadowBlur = 36;
    ctx.shadowOffsetX = 18;
    ctx.shadowOffsetY = 28;

    // Glass Tint Lens
    ctx.beginPath();
    ctx.arc(0, 0, 220, 0, Math.PI * 2);
    ctx.fillStyle = 'rgba(240, 249, 255, 0.12)';
    ctx.fill();

    // Brass Ring Frame Gradient
    const rimGrad = ctx.createLinearGradient(-220, -220, 220, 220);
    rimGrad.addColorStop(0.0, '#FEF08A');
    rimGrad.addColorStop(0.3, '#EAB308');
    rimGrad.addColorStop(0.7, '#CA8A04');
    rimGrad.addColorStop(1.0, '#78350F');
    ctx.strokeStyle = rimGrad;
    ctx.lineWidth = 26;
    ctx.stroke();

    // Inner Specular Reflection Ring
    ctx.beginPath();
    ctx.arc(0, 0, 205, 0, Math.PI * 2);
    ctx.strokeStyle = 'rgba(255, 255, 255, 0.35)';
    ctx.lineWidth = 4;
    ctx.stroke();
    ctx.restore();

    // Moving Specular Glint Arc on Glass Lens
    ctx.save();
    ctx.beginPath();
    ctx.arc(0, 0, 210, 0, Math.PI * 2);
    ctx.clip();
    const glintX = this.lerp(-260, 260, glintProgress);
    const glintGrad = ctx.createLinearGradient(glintX - 70, -200, glintX + 70, 200);
    glintGrad.addColorStop(0.0, 'rgba(255, 255, 255, 0)');
    glintGrad.addColorStop(0.5, 'rgba(255, 255, 255, 0.28)');
    glintGrad.addColorStop(1.0, 'rgba(255, 255, 255, 0)');
    ctx.fillStyle = glintGrad;
    ctx.fillRect(-220, -220, 440, 440);
    ctx.restore();

    // Turned Rosewood Handle
    ctx.save();
    ctx.translate(0, 220);
    ctx.fillStyle = '#451A03';
    ctx.beginPath();
    ctx.roundRect(-24, 0, 48, 260, 20);
    ctx.fill();
    ctx.strokeStyle = '#270E02';
    ctx.lineWidth = 3;
    ctx.stroke();

    // Brass ferrule on handle
    ctx.fillStyle = '#EAB308';
    ctx.fillRect(-26, 0, 52, 28);
    ctx.restore();

    ctx.restore();
  }

  // --- LAYER 5: ANIMATED BLOOD ERYTHROCYTES STREAM ---
  drawStreamingBloodCells(capX, capY, flowCycle) {
    const ctx = this.ctx;
    ctx.save();
    ctx.translate(capX, capY);

    for (let i = 0; i < 20; i++) {
      const tCell = ((i / 20) + flowCycle) % 1.0;
      const diagDist = this.lerp(-320, 320, tCell);
      const lateralJitter = Math.sin(i * 4.2 + tCell * 6) * 32;

      const cx = diagDist * 0.707 + lateralJitter * 0.707;
      const cy = -diagDist * 0.707 + lateralJitter * 0.707;
      const radius = 16 + Math.sin(i * 1.5) * 4;

      ctx.save();
      ctx.shadowColor = 'rgba(239, 68, 68, 0.7)';
      ctx.shadowBlur = 10;

      const cellGrad = ctx.createRadialGradient(cx - 3, cy - 3, 2, cx, cy, radius);
      cellGrad.addColorStop(0.0, '#FECACA');
      cellGrad.addColorStop(0.5, '#DC2626');
      cellGrad.addColorStop(1.0, '#7F1D1D');

      ctx.fillStyle = cellGrad;
      ctx.beginPath();
      ctx.ellipse(cx, cy, radius, radius * 0.75, -0.785 + i * 0.2, 0, Math.PI * 2);
      ctx.fill();
      ctx.restore();
    }
    ctx.restore();
  }

  // --- LAYER 6: HIGH-CONTRAST METRIC COUNTER SLAM ---
  drawMetricCounterPlate(cx, cy, percentValue, label = 'STORAGE METRIC') {
    const ctx = this.ctx;
    ctx.save();
    ctx.translate(cx, cy);

    ctx.fillStyle = '#0F172A';
    ctx.strokeStyle = '#F59E0B';
    ctx.lineWidth = 4;
    ctx.shadowColor = 'rgba(0, 0, 0, 0.5)';
    ctx.shadowBlur = 24;
    ctx.shadowOffsetY = 12;
    ctx.beginPath();
    ctx.roundRect(-260, -75, 520, 150, 22);
    ctx.fill();
    ctx.stroke();

    ctx.font = '900 82px ImpactFont, Impact, sans-serif';
    ctx.fillStyle = '#F59E0B';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(`${percentValue}% PACKED`, 0, -10);

    ctx.font = '700 22px JBM, monospace';
    ctx.fillStyle = '#94A3B8';
    ctx.fillText(label, 0, 42);

    ctx.restore();
  }

  // --- LAYER 7: RUBBER STAMP IMPACT ON POLAROID ---
  drawRubberStamp(cx, cy, scale, text = '100% INVISIBLE', color = '#10B981', bgColor = '#064E3B') {
    const ctx = this.ctx;
    ctx.save();
    ctx.translate(cx, cy);
    ctx.rotate(-0.06);
    ctx.scale(scale, scale);

    // Outer Box
    ctx.fillStyle = bgColor;
    ctx.strokeStyle = color;
    ctx.lineWidth = 5;
    ctx.shadowColor = 'rgba(6, 78, 59, 0.6)';
    ctx.shadowBlur = 20;
    ctx.beginPath();
    ctx.roundRect(-220, -50, 440, 100, 16);
    ctx.fill();
    ctx.stroke();

    // Inner Rim
    ctx.strokeStyle = 'rgba(167, 243, 208, 0.4)';
    ctx.lineWidth = 2;
    ctx.beginPath();
    ctx.roundRect(-212, -42, 424, 84, 12);
    ctx.stroke();

    // Bold Impact Text
    ctx.font = '900 48px ImpactFont, Impact, sans-serif';
    ctx.fillStyle = '#A7F3D0';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(text, 0, 0);

    ctx.restore();
  }
}
