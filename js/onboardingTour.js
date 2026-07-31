'use strict';
// ═══════════════════════════════════════════════════════════════════
// TAG TEAM — Onboarding Tour (新手導覽)
// Pure frontend overlay — does NOT touch game logic
// ═══════════════════════════════════════════════════════════════════

const OnboardingTour = (() => {

  /* ── State ─────────────────────────────────────────────── */
  let overlay, tooltip, titleEl, textEl, prevBtn, nextBtn, skipBtn, counterEl;
  let focusRing;
  let maskTop, maskLeft, maskRight, maskBottom;
  let steps = [];
  let currentIndex = -1;
  let active = false;
  let isTransitioning = false;

  const STORAGE_KEY = 'tagteam_tour_done';
  const MASK_PAD = 8; // px padding around target

  /* ── Step definitions ──────────────────────────────────── */
  function getSteps() {
    return [
      {
        // Step 1: Welcome
        title: '🎮 歡迎來到 Tag Team！',
        text: 'Tag Team 是一款雙人組隊的自動戰鬥卡牌遊戲。\n每位玩家選擇 2 名鬥士組隊，透過翻牌與策略構築來擊敗對手！\n讓我們一步步認識遊戲介面吧。',
        placement: 'center',
        screen: 'screen-menu'
      },
      {
        // Step 2: Difficulty
        title: '🤖 選擇電腦難度',
        text: '在這裡可以選擇電腦對手的 AI 難度：\n• 😊 簡單 — 適合新手練習\n• ⚔️ 普通 — 標準挑戰\n• 💀 困難 — 高手對決',
        selectors: ['.difficulty-section'],
        placement: 'bottom',
        screen: 'screen-menu'
      },
      {
        // Step 3: Start options
        title: '🚀 三種開局方式',
        text: '• 🎮 指定選角 — 自己挑選雙方鬥士\n• 🎲 隨機選角 — 系統隨機分配\n• ⭐ 推薦陣容 — 使用預設的經典對決組合\n\n新手建議先從「推薦陣容」開始體驗！',
        selectors: ['#btn-start-game', '#btn-start-random', '#btn-recommended'],
        placement: 'bottom',
        screen: 'screen-menu'
      },
      {
        // Step 4: Char select intro
        title: '🦸 選角畫面',
        text: '點擊「指定選角」後，會出現所有可用的鬥士卡片。\n\n依序點選：\n1️⃣ 先選 2 名「我方鬥士」\n2️⃣ 再選 2 名「電腦鬥士」\n\n每位鬥士都有獨特的能力與卡牌組合！',
        placement: 'center',
        screen: 'screen-menu'
      },
      {
        // Step 5: Deck order intro
        title: '📋 決定起始牌序',
        text: '選角完成後，你會看到 2 張起始牌。\n你可以決定哪張牌先翻出。\n\n⚠️ 重要：一旦決定，本場的牌序永遠不會洗牌！\n牌序策略是致勝的關鍵之一。',
        placement: 'center',
        screen: 'screen-menu'
      },
      {
        // Step 6: Battle — CPU side
        title: '🤖 電腦鬥士版（左側）',
        text: '戰鬥畫面的左側是電腦的兩名鬥士。\n\n每位鬥士會顯示：\n❤️ HP 血量條\n⚡ 力量值\n🎯 各角色的專屬特殊軌跡\n\n當 HP 歸零時，鬥士會被 KO！',
        selectors: ['.cpu-col'],
        placement: 'right',
        screen: 'screen-game',
        requireScreen: true
      },
      {
        // Step 7: Battle — Player side
        title: '👤 玩家鬥士版（右側）',
        text: '右側是你的兩名鬥士。\n\n注意觀察：\n• HP 減少時會有紅色閃光與震動\n• 補血時會有綠色光暈與飄字\n• 力量值變化也會有對應動畫提示\n\n善用角色的專屬技能是獲勝的關鍵！',
        selectors: ['.player-col'],
        placement: 'left',
        screen: 'screen-game',
        requireScreen: true
      },
      {
        // Step 8: Card slots
        title: '🃏 出牌區',
        text: '每回合雙方各翻出一張牌，在此處顯示。\n\n左邊是電腦的牌，右邊是你的牌。\n翻牌後可以先觀察雙方的牌再決定結算。',
        selectors: ['.card-slots-row'],
        placement: 'bottom',
        screen: 'screen-game',
        requireScreen: true
      },
      {
        // Step 9: Player deck
        title: '👆 玩家牌庫（點擊翻牌）',
        text: '這是你的戰鬥牌庫。\n\n每一輪開始時，👆 點擊這裡來翻出下一張牌。\n牌庫會顯示剩餘牌數。\n當牌庫用完，就會進入構築階段。',
        selectors: ['#player-fight-deck-clickable'],
        placement: 'top',
        screen: 'screen-game',
        requireScreen: true
      },
      {
        // Step 10: Resolve button
        title: '⚔️ 發動戰鬥！',
        text: '翻牌完成後，點擊這個按鈕來結算本輪效果。\n\n雙方的攻擊、防禦、特殊能力都會在此時一次結算。\n結算結果會顯示在右方的戰鬥日誌中。',
        selectors: ['#btn-resolve-turn'],
        placement: 'top',
        screen: 'screen-game',
        requireScreen: true
      },
      {
        // Step 11: Battle log
        title: '📜 戰鬥日誌',
        text: '這裡會即時記錄每一輪的戰鬥事件：\n• 攻擊傷害與補血\n• 格擋與特殊能力發動\n• KO 擊倒紀錄\n\n如果不確定發生了什麼，看日誌就對了！',
        selectors: ['.log-panel'],
        placement: 'left',
        screen: 'screen-game',
        requireScreen: true
      },
      {
        // Step 12: Build phase intro
        title: '🔨 構築階段',
        text: '每輪戰鬥結束後會進入構築階段：\n\n1️⃣ 從構築牌庫抽出 3 張牌\n2️⃣ 選擇 1 張插入你的戰鬥牌庫\n3️⃣ 決定插入的位置（牌序很重要！）\n4️⃣ 剩下 2 張放回構築牌庫底部\n\n構築完成後，新的一回合戰鬥就開始了！',
        placement: 'center',
        screen: 'screen-menu'
      },
      {
        // Step 13: Ending
        title: '🎉 導覽完成！',
        text: '你已經了解 Tag Team 的基本玩法了！\n\n🏆 勝利條件：讓對手的兩名鬥士都被 KO。\n\n隨時可以點選主選單的「🧭 新手導覽」重新查看教學。\n祝你遊戲愉快，享受戰鬥的樂趣！',
        placement: 'center',
        screen: 'screen-menu'
      }
    ];
  }

  /* ── Helpers ────────────────────────────────────────────── */

  function ensureScreen(screenId) {
    // Use the same mechanism as GameUI.showScreen — toggle .active class
    const screens = document.querySelectorAll('.screen');
    screens.forEach(s => s.classList.remove('active'));
    const el = document.getElementById(screenId);
    if (el) { el.classList.add('active'); }
  }

  function getUnionRect(elements) {
    const rects = elements
      .filter(Boolean)
      .map(el => el.getBoundingClientRect())
      .filter(r => r.width > 0 && r.height > 0);
    if (!rects.length) return null;
    return {
      left: Math.min(...rects.map(r => r.left)),
      top: Math.min(...rects.map(r => r.top)),
      right: Math.max(...rects.map(r => r.right)),
      bottom: Math.max(...rects.map(r => r.bottom)),
      get width() { return this.right - this.left; },
      get height() { return this.bottom - this.top; }
    };
  }

  function animateScrollTo(targetY, duration = 400) {
    return new Promise(resolve => {
      const startY = window.scrollY;
      const diff = targetY - startY;
      if (Math.abs(diff) < 1) { resolve(); return; }
      const start = performance.now();
      const step = now => {
        const elapsed = now - start;
        const t = Math.min(1, elapsed / duration);
        const eased = 1 - Math.pow(1 - t, 3);
        window.scrollTo(0, startY + diff * eased);
        if (t < 1) requestAnimationFrame(step);
        else resolve();
      };
      requestAnimationFrame(step);
    });
  }

  /* ── Mask positioning ──────────────────────────────────── */

  function positionMask(rect) {
    if (!rect) {
      // Full-screen mask (center placement)
      maskTop.style.cssText = 'top:0;left:0;width:100%;height:100%;';
      maskLeft.style.cssText = 'display:none;';
      maskRight.style.cssText = 'display:none;';
      maskBottom.style.cssText = 'display:none;';
      focusRing.style.cssText = 'display:none;';
      return;
    }

    const pad = MASK_PAD;
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    const l = Math.max(0, rect.left - pad);
    const t = Math.max(0, rect.top - pad);
    const r = Math.min(vw, rect.right + pad);
    const b = Math.min(vh, rect.bottom + pad);

    // Top mask
    maskTop.style.cssText = `top:0; left:0; width:100%; height:${t}px;`;
    // Left mask
    maskLeft.style.cssText = `top:${t}px; left:0; width:${l}px; height:${b - t}px;`;
    // Right mask
    maskRight.style.cssText = `top:${t}px; left:${r}px; width:${vw - r}px; height:${b - t}px;`;
    // Bottom mask
    maskBottom.style.cssText = `top:${b}px; left:0; width:100%; height:${vh - b}px;`;

    // Show all masks
    [maskTop, maskLeft, maskRight, maskBottom].forEach(m => m.style.display = '');

    // Focus ring
    focusRing.style.cssText = `
      display: block;
      left: ${l}px; top: ${t}px;
      width: ${r - l}px; height: ${b - t}px;
    `;
  }

  /* ── Tooltip positioning ───────────────────────────────── */

  function positionTooltip(rect, placement) {
    tooltip.className = 'tour-tooltip'; // reset
    const arrow = tooltip.querySelector('.tour-tooltip-arrow');

    if (placement === 'center' || !rect) {
      tooltip.classList.add('tour-tooltip--center');
      tooltip.style.cssText = `
        position: fixed;
        top: 50%; left: 50%;
        transform: translate(-50%, -50%);
      `;
      if (arrow) arrow.style.display = 'none';
      return;
    }

    if (arrow) arrow.style.display = '';
    tooltip.classList.add(`tour-tooltip--${placement}`);

    const pad = MASK_PAD + 12;
    const ttRect = tooltip.getBoundingClientRect();
    let left, top;

    switch (placement) {
      case 'bottom':
        left = rect.left + (rect.right - rect.left) / 2 - ttRect.width / 2;
        top = rect.bottom + pad;
        break;
      case 'top':
        left = rect.left + (rect.right - rect.left) / 2 - ttRect.width / 2;
        top = rect.top - pad - ttRect.height;
        break;
      case 'left':
        left = rect.left - pad - ttRect.width;
        top = rect.top + (rect.bottom - rect.top) / 2 - ttRect.height / 2;
        break;
      case 'right':
        left = rect.right + pad;
        top = rect.top + (rect.bottom - rect.top) / 2 - ttRect.height / 2;
        break;
    }

    // Clamp to viewport
    const vw = window.innerWidth;
    const vh = window.innerHeight;
    left = Math.max(12, Math.min(left, vw - ttRect.width - 12));
    top = Math.max(12, Math.min(top, vh - ttRect.height - 12));

    tooltip.style.cssText = `
      position: fixed;
      left: ${left}px; top: ${top}px;
    `;
  }

  /* ── Show step ─────────────────────────────────────────── */

  async function showStep(index) {
    if (isTransitioning) return;
    if (index < 0 || index >= steps.length) return;
    isTransitioning = true;

    const step = steps[index];
    currentIndex = index;

    // Switch screen if needed
    if (step.screen) {
      ensureScreen(step.screen);
    }

    // Wait for layout
    await new Promise(r => requestAnimationFrame(() => requestAnimationFrame(() => setTimeout(r, 60))));

    // Get target elements
    let targetEls = [];
    if (step.selectors) {
      targetEls = step.selectors
        .map(s => document.querySelector(s))
        .filter(Boolean);
    }

    const rect = targetEls.length > 0 ? getUnionRect(targetEls) : null;

    // Scroll target into view if needed
    if (rect) {
      const viewH = window.innerHeight;
      if (rect.top < 0 || rect.bottom > viewH) {
        const scrollTarget = window.scrollY + rect.top - viewH / 4;
        await animateScrollTo(Math.max(0, scrollTarget));
        // Recalculate rect after scroll
        await new Promise(r => requestAnimationFrame(() => setTimeout(r, 60)));
      }
    }

    // Recalc rect after potential scroll
    let finalRect = null;
    if (targetEls.length > 0) {
      finalRect = getUnionRect(targetEls);
    }

    // Position mask & ring
    positionMask(finalRect);

    // Update content
    titleEl.textContent = step.title;
    textEl.textContent = step.text;

    // Update counter & progress bar
    counterEl.textContent = `${index + 1} / ${steps.length}`;
    const progressFill = document.getElementById('tour-progress-fill');
    if (progressFill) {
      progressFill.style.width = `${((index + 1) / steps.length) * 100}%`;
    }

    // Button states
    prevBtn.disabled = index === 0;
    nextBtn.textContent = index === steps.length - 1 ? '✅ 完成' : '下一步 →';

    // Position tooltip (need to render first to get size)
    tooltip.style.visibility = 'hidden';
    tooltip.style.display = 'block';
    await new Promise(r => requestAnimationFrame(r));
    positionTooltip(finalRect, step.placement);
    tooltip.style.visibility = '';

    // Animate in
    tooltip.classList.add('tour-tooltip--visible');

    isTransitioning = false;
  }

  /* ── Navigation ────────────────────────────────────────── */

  function next() {
    if (isTransitioning) return;
    if (currentIndex >= steps.length - 1) {
      stop();
      return;
    }
    showStep(currentIndex + 1);
  }

  function prev() {
    if (isTransitioning) return;
    if (currentIndex <= 0) return;
    showStep(currentIndex - 1);
  }

  function stop() {
    active = false;
    currentIndex = -1;
    overlay.classList.remove('tour-overlay--active');
    tooltip.classList.remove('tour-tooltip--visible');
    document.removeEventListener('keydown', handleKeydown);
    window.removeEventListener('resize', handleResize);

    // Restore to menu screen
    ensureScreen('screen-menu');

    // Mark as done
    try { localStorage.setItem(STORAGE_KEY, '1'); } catch(e) {}
  }

  /* ── Event handlers ────────────────────────────────────── */

  function handleKeydown(e) {
    if (!active) return;
    if (e.key === 'Escape') { stop(); e.preventDefault(); }
    if (e.key === 'ArrowRight' || e.key === 'Enter') { next(); e.preventDefault(); }
    if (e.key === 'ArrowLeft') { prev(); e.preventDefault(); }
  }

  let resizeTimer;
  function handleResize() {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(() => {
      if (active && currentIndex >= 0) showStep(currentIndex);
    }, 200);
  }

  /* ── Public API ────────────────────────────────────────── */

  function init() {
    overlay = document.getElementById('tour-overlay');
    tooltip = document.getElementById('tour-tooltip');
    titleEl = document.getElementById('tour-step-title');
    textEl = document.getElementById('tour-step-text');
    prevBtn = document.getElementById('tour-prev-btn');
    nextBtn = document.getElementById('tour-next-btn');
    skipBtn = document.getElementById('tour-skip-btn');
    counterEl = document.getElementById('tour-step-counter');
    focusRing = document.getElementById('tour-focus-ring');
    maskTop = document.getElementById('tour-mask-top');
    maskLeft = document.getElementById('tour-mask-left');
    maskRight = document.getElementById('tour-mask-right');
    maskBottom = document.getElementById('tour-mask-bottom');

    if (!overlay || !tooltip) return;

    prevBtn?.addEventListener('click', () => prev());
    nextBtn?.addEventListener('click', () => next());
    skipBtn?.addEventListener('click', () => stop());

    // Restart button in menu
    document.getElementById('btn-tour')?.addEventListener('click', () => start());

    // Auto-start for first visit
    try {
      if (!localStorage.getItem(STORAGE_KEY)) {
        setTimeout(() => start(), 600);
      }
    } catch(e) {}
  }

  function start() {
    if (active) return;
    active = true;
    steps = getSteps();
    currentIndex = -1;
    isTransitioning = false;

    // Ensure we're on menu screen
    ensureScreen('screen-menu');

    overlay.classList.add('tour-overlay--active');
    document.addEventListener('keydown', handleKeydown);
    window.addEventListener('resize', handleResize);

    showStep(0);
  }

  return { init, start };
})();

document.addEventListener('DOMContentLoaded', () => {
  // Small delay to let other modules initialize first
  setTimeout(() => OnboardingTour.init(), 300);
});
