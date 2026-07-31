'use strict';
// ═══════════════════════════════════════════════════════════════════
// TAG TEAM — Onboarding Tour (新手導覽 v3 — 分階段構築教學版)
// Pure frontend overlay & demo state — does NOT touch game logic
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

  /* ── Demo Battle Setup Helper ──────────────────────────── */
  function setupDemoBattle() {
    if (typeof GameEngine !== 'undefined' && typeof GameUI !== 'undefined') {
      if (!window._tourDemoInited) {
        window._tourDemoInited = true;
        try {
          GameEngine.initGame(['JOAN', 'CHING'], ['BODVAR', 'WONG'], 'NORMAL', 0);
        } catch(e) {}
      }
      GameUI.renderGameScreen();
    }
  }

  /* ── Step definitions ──────────────────────────────────── */
  function getSteps() {
    return [
      {
        // Step 1: Welcome
        title: '🎮 歡迎來到 Tag Team！',
        text: 'Tag Team 是一款雙人組隊的自動戰鬥卡牌遊戲。\n每位玩家選擇 2 名鬥士組隊，透過翻牌與策略構築來擊敗對手！\n讓我們一步步認識遊戲介面吧。',
        placement: 'center',
        beforeShow: () => {
          if (typeof GameUI !== 'undefined') GameUI.renderMenu();
        }
      },
      {
        // Step 2: Difficulty
        title: '🤖 選擇電腦難度',
        text: '在這裡可以選擇電腦對手的 AI 難度：\n• 😊 簡單 — 適合新手練習\n• ⚔️ 普通 — 標準挑戰\n• 💀 困難 — 高手對決',
        selectors: ['.difficulty-section'],
        placement: 'bottom',
        beforeShow: () => {
          if (typeof GameUI !== 'undefined') GameUI.renderMenu();
        }
      },
      {
        // Step 3: Start options
        title: '🚀 三種開局方式',
        text: '• 🎮 指定選角 — 自己挑選雙方鬥士\n• 🎲 隨機選角 — 系統隨機分配\n• ⭐ 推薦陣容 — 使用預設的經典對決組合\n\n新手建議先從「推薦陣容」開始體驗！',
        selectors: ['#btn-start-game', '#btn-start-random', '#btn-recommended'],
        placement: 'bottom',
        beforeShow: () => {
          if (typeof GameUI !== 'undefined') GameUI.renderMenu();
        }
      },
      {
        // Step 4: Char select demo
        title: '🦸 選角畫面範例',
        text: '進入選角畫面後，會顯示所有可選的鬥士卡片（如圖）。\n\n依序點選：\n1️⃣ 先選擇 2 名「我方鬥士」（如：貞德 + 鄭一嫂）\n2️⃣ 再選擇 2 名「電腦鬥士」（如：Bödvar + 黃飛鴻）\n\n每位鬥士都有獨特技能與初始能力！',
        selectors: ['#char-select-grid'],
        placement: 'bottom',
        beforeShow: () => {
          if (typeof GameUI !== 'undefined' && GameUI.renderCharSelect) {
            GameUI.renderCharSelect();
          }
        }
      },
      {
        // Step 5: Deck order demo
        title: '📋 決定起始牌序範例',
        text: '選完角色後，在此畫面決定 2 張起始牌哪張先翻出。\n例如圖中展示了「貞德」與「鄭一嫂」的起始卡牌。\n點擊「🔄 交換順序」即可更換發動順序。\n\n⚠️ 一旦決定，本場牌序永遠不會洗牌！',
        selectors: ['#deck-order-cards'],
        placement: 'bottom',
        beforeShow: () => {
          if (typeof GameUI !== 'undefined' && GameUI.renderDeckOrder && typeof GAME_DATA !== 'undefined') {
            const pIds = ['JOAN', 'CHING'];
            const startCards = pIds.map(id => GAME_DATA.FIGHTERS[id]?.startingCard).filter(Boolean);
            GameUI.renderDeckOrder(pIds, startCards);
          }
        }
      },
      {
        // Step 6: Battle — CPU side demo
        title: '🤖 電腦鬥士版（左側範例）',
        text: '戰鬥畫面的左側是電腦的兩名鬥士（如圖例：Bödvar 與 黃飛鴻）。\n\n每位鬥士會即時顯示：\n❤️ HP 血量條\n⚡ 力量值\n🥋 專屬動作與計數軌跡\n\n當 HP 歸零時，鬥士將會被 KO！',
        selectors: ['.cpu-col'],
        placement: 'right',
        beforeShow: () => {
          setupDemoBattle();
        }
      },
      {
        // Step 7: Battle — Player side demo
        title: '👤 玩家鬥士版（右側範例）',
        text: '戰鬥畫面的右側是你的兩名鬥士（如圖例：貞德 與 鄭一嫂）。\n\n實時顯示：\n• 受擊時的閃光與震動特效\n• 補血時的綠光與飄字\n• 力量增減與專屬技能動畫！',
        selectors: ['.player-col'],
        placement: 'left',
        beforeShow: () => {
          setupDemoBattle();
        }
      },
      {
        // Step 8: Player deck first (Requirement 5: 先介紹玩家牌庫)
        title: '👆 玩家牌庫（點擊翻牌）',
        text: '這是你的戰鬥牌庫。\n\n每一輪開始時，👆 點擊右下角的玩家牌庫進行翻牌。\n牌庫會顯示當前剩餘張數。牌庫用完後將進入構築階段！',
        selectors: ['#player-fight-deck-clickable'],
        placement: 'top',
        beforeShow: () => {
          setupDemoBattle();
        }
      },
      {
        // Step 9: Card slots next (Requirement 5: 再介紹出牌區，顯示起始牌)
        title: '🃏 出牌區（起始卡牌示範）',
        text: '翻牌後，雙方翻出的卡牌在此處顯示。\n\n圖中展示了剛在「起始牌序」舉例的貞德起始卡牌與電腦的 Bödvar 卡牌！\n確認卡牌效果後，即可點擊「發動戰鬥！」進行結算。',
        selectors: ['.card-slots-row'],
        placement: 'bottom',
        beforeShow: () => {
          setupDemoBattle();
          if (typeof GameUI !== 'undefined' && typeof GAME_DATA !== 'undefined') {
            const joanStart = GAME_DATA.FIGHTERS.JOAN?.startingCard;
            const bodvarStart = GAME_DATA.FIGHTERS.BODVAR?.startingCard;
            if (joanStart && bodvarStart) {
              GameUI.showTurnCards(joanStart, bodvarStart);
            }
          }
        }
      },
      {
        // Step 10: Resolve button
        title: '⚔️ 發動戰鬥！',
        text: '翻牌完成後，點擊這個按鈕來結算本輪效果。\n\n雙方的攻擊、防禦、特殊能力都會在此時一次結算。',
        selectors: ['#btn-resolve-turn'],
        placement: 'top',
        beforeShow: () => {
          setupDemoBattle();
          if (typeof GameUI !== 'undefined' && typeof GAME_DATA !== 'undefined') {
            const joanStart = GAME_DATA.FIGHTERS.JOAN?.startingCard;
            const bodvarStart = GAME_DATA.FIGHTERS.BODVAR?.startingCard;
            if (joanStart && bodvarStart) {
              GameUI.showTurnCards(joanStart, bodvarStart);
            }
          }
        }
      },
      {
        // Step 11: Battle log
        title: '📜 戰鬥日誌',
        text: '最右側的日誌面板會即時記錄每輪的詳細事件：\n• 傷害與補血數值\n• 格擋與特殊能力觸發\n• 鬥士 KO 訊息',
        selectors: ['.log-panel'],
        placement: 'left',
        beforeShow: () => {
          setupDemoBattle();
        }
      },
      {
        // Step 12: Build Phase Step 1 - Drawn cards selection
        title: '🔨 構築階段 (1/3)：選擇 1 張卡牌',
        text: '當戰鬥牌庫抽完後會進入構築階段：\n\n1️⃣ 從構築牌庫抽出 3 張卡牌（如圖中高亮顯示區）\n2️⃣ 仔細閱讀卡牌說明與傷害效果\n3️⃣ 點擊「選擇此牌」挑選 1 張要加入戰鬥牌庫的卡牌！',
        selectors: ['#drawn-cards-container'],
        placement: 'bottom',
        beforeShow: () => {
          setupDemoBattle();
          if (typeof GameUI !== 'undefined' && GameUI.renderBuildPhase && typeof GAME_DATA !== 'undefined') {
            const drawn = ['JOAN-02', 'CHING-02', 'JOAN-03'];
            const currentDeck = ['JOAN-01', 'CHING-01'];
            GameUI.renderBuildPhase(drawn, currentDeck, () => {});
          }
        }
      },
      {
        // Step 13: Build Phase Step 2 - Insert position
        title: '📌 構築階段 (2/3)：選擇插入位置',
        text: '選好要加入的卡牌後，右側會呈現當前的戰鬥牌庫：\n\n1️⃣ 點擊 ▼ 插入 按鈕決定要把新卡牌插入牌庫的哪個精確位置\n2️⃣ 放在第一張？最後一張？還是中間？位置順序將影響後續翻牌的發動節奏！',
        selectors: ['#deck-insert-container'],
        placement: 'left',
        beforeShow: () => {
          setupDemoBattle();
          if (typeof GameUI !== 'undefined' && GameUI.renderBuildPhase && typeof GAME_DATA !== 'undefined') {
            const drawn = ['JOAN-02', 'CHING-02', 'JOAN-03'];
            const currentDeck = ['JOAN-01', 'CHING-01'];
            GameUI.renderBuildPhase(drawn, currentDeck, () => {});
            // Select the 1st card so insert slots and preview are active!
            const btn = document.querySelector('.btn-select-build-card');
            if (btn) btn.click();
          }
        }
      },
      {
        // Step 14: Build Phase Step 3 - Return remaining cards
        title: '🔄 構築階段 (3/3)：剩餘 2 張放回底部',
        text: '沒被選中的剩餘 2 張卡牌不會浪費：\n\n1️⃣ 它們會被放回構築牌庫的底部\n2️⃣ 點擊「🔄 交換順序」可以決定這 2 張牌放回底部的先後順序！\n3️⃣ 最後點擊下方「✅ 確認插入，繼續戰鬥」即可開始新一輪戰鬥！',
        selectors: ['.return-section'],
        placement: 'top',
        beforeShow: () => {
          setupDemoBattle();
          if (typeof GameUI !== 'undefined' && GameUI.renderBuildPhase && typeof GAME_DATA !== 'undefined') {
            const drawn = ['JOAN-02', 'CHING-02', 'JOAN-03'];
            const currentDeck = ['JOAN-01', 'CHING-01'];
            GameUI.renderBuildPhase(drawn, currentDeck, () => {});
            // Select the 1st card so return order cards are rendered!
            const btn = document.querySelector('.btn-select-build-card');
            if (btn) btn.click();
          }
        }
      },
      {
        // Step 15: Ending
        title: '🎉 導覽完成！',
        text: '你已經了解 Tag Team 的完整遊玩流程與介面了！\n\n🏆 勝利條件：擊倒對手的兩名鬥士。\n\n隨時可以點選主選單的「🧭 新手導覽」重新查看教學。\n祝你遊玩愉快！',
        placement: 'center',
        beforeShow: () => {
          if (typeof GameUI !== 'undefined') GameUI.renderMenu();
        }
      }
    ];
  }

  /* ── Helpers ────────────────────────────────────────────── */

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

    try {
      const step = steps[index];
      currentIndex = index;

      // Run step's beforeShow setup if provided
      if (typeof step.beforeShow === 'function') {
        try {
          step.beforeShow();
        } catch(err) {
          console.error('Error in step beforeShow:', err);
        }
      }

      // Wait for DOM layout update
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
    } catch(err) {
      console.error('Error showing tour step:', err);
    } finally {
      isTransitioning = false;
    }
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
    window._tourDemoInited = false;
    overlay.classList.remove('tour-overlay--active');
    tooltip.classList.remove('tour-tooltip--visible');
    document.removeEventListener('keydown', handleKeydown);
    window.removeEventListener('resize', handleResize);

    // Restore to menu screen
    if (typeof GameUI !== 'undefined' && GameUI.renderMenu) {
      GameUI.renderMenu();
    }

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
    window._tourDemoInited = false;
    steps = getSteps();
    currentIndex = -1;
    isTransitioning = false;

    // Ensure we start on menu screen
    if (typeof GameUI !== 'undefined' && GameUI.renderMenu) {
      GameUI.renderMenu();
    }

    overlay.classList.add('tour-overlay--active');
    document.addEventListener('keydown', handleKeydown);
    window.addEventListener('resize', handleResize);

    showStep(0);
  }

  return { init, start };
})();

document.addEventListener('DOMContentLoaded', () => {
  setTimeout(() => OnboardingTour.init(), 300);
});
