const fs = require('fs');
const path = require('path');
const vm = require('vm');
const assert = require('assert');

const root = path.resolve(__dirname, '..');

function loadBrowserScripts() {
  const sandbox = {
    console,
    window: {
      addLogEntry: () => {},
    },
  };
  sandbox.global = sandbox;

  const context = vm.createContext(sandbox);
  for (const file of [
    'js/gameData.js',
    'js/gameEngine.js',
    'js/aiEngine.js',
  ]) {
    const source = fs.readFileSync(path.join(root, file), 'utf8');
    vm.runInContext(source, context, { filename: file });
  }
  vm.runInContext(`
    globalThis.GAME_DATA = GAME_DATA;
    globalThis.GameEngine = GameEngine;
    globalThis.AIEngine = AIEngine;
  `, context);

  return context;
}

function assertDataIntegrity(GAME_DATA) {
  const fighterIds = Object.keys(GAME_DATA.FIGHTERS);
  const cardIds = Object.keys(GAME_DATA.CARDS);

  assert.strictEqual(fighterIds.length, 12, 'expected 12 fighters');
  assert.strictEqual(cardIds.length, 120, 'expected 120 cards');

  for (const [id, fighter] of Object.entries(GAME_DATA.FIGHTERS)) {
    assert.ok(fighter.startingCard, `${id} is missing a starting card`);
    assert.ok(GAME_DATA.CARDS[fighter.startingCard], `${id} starting card does not exist`);
  }

  for (const [id, card] of Object.entries(GAME_DATA.CARDS)) {
    assert.ok(GAME_DATA.FIGHTERS[card.owner], `${id} has unknown owner ${card.owner}`);
    assert.ok(Array.isArray(card.effects), `${id} effects must be an array`);
  }
}

function playRecommendedGameSmoke(GAME_DATA, GameEngine, AIEngine) {
  const setup = GAME_DATA.RECOMMENDED_SETUP;
  const state = GameEngine.initGame(setup.player, setup.cpu, 'NORMAL', -1);
  GameEngine.setPlayerDeckOrder(setup.player.map(id => GAME_DATA.FIGHTERS[id].startingCard));

  assert.strictEqual(state.phase, 'FIGHT');
  assert.deepStrictEqual(state.player.fighters.map(f => f.id), setup.player);
  assert.deepStrictEqual(state.cpu.fighters.map(f => f.id), setup.cpu);
  assert.strictEqual(state.player.fightDeck.length, 2);
  assert.strictEqual(state.cpu.fightDeck.length, 2);

  let result;
  for (let i = 0; i < 10; i++) {
    result = GameEngine.resolveTurn();
    if (result.done) break;
  }
  assert.ok(result && result.done, 'first fight phase should finish');

  GameEngine.endFightPhase();
  assert.strictEqual(GameEngine.getState().phase, 'BUILD');

  const afterFight = GameEngine.getState();
  const cpuDrawn = GameEngine.drawBuildCards('CPU');
  if (cpuDrawn.length) {
    const cpuDecision = AIEngine.decideBuildPhase(cpuDrawn, afterFight.cpu, afterFight.player, 'NORMAL');
    GameEngine.insertCardIntoFightDeck('CPU', cpuDecision.chosenCard, cpuDecision.insertPos, cpuDecision.returnCards);
  }

  const playerDrawn = GameEngine.drawBuildCards('PLAYER');
  if (playerDrawn.length) {
    GameEngine.insertCardIntoFightDeck('PLAYER', playerDrawn[0], 0, playerDrawn.slice(1));
  }

  GameEngine.startFightPhase();
  const next = GameEngine.getState();
  assert.strictEqual(next.phase, 'FIGHT');
  assert.strictEqual(next.round, 2);
  assert.ok(next.player.fightDeck.length >= 2, 'player fight deck should remain playable');
  assert.ok(next.cpu.fightDeck.length >= 2, 'cpu fight deck should remain playable');
}

function assertReanimationKeepsOriginalOpponent(GameEngine) {
  const state = GameEngine.initGame(['GOLEM', 'FEY'], ['WILD', 'MEPHISTO'], 'NORMAL', 0);
  state.player.fightDeck = ['GOL-02'];
  state.cpu.fightDeck = ['MEP-06'];

  const golem = state.player.fighters.find(f => f.id === 'GOLEM');
  const fey = state.player.fighters.find(f => f.id === 'FEY');
  const wild = state.cpu.fighters.find(f => f.id === 'WILD');
  const mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  golem.power = 2;
  golem.golemReanimationActive = true;
  golem.golemProtectToken = false;
  fey.golemProtectToken = true;
  wild.hp = 5;
  mephisto.hp = 10;
  mephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();

  assert.strictEqual(wild.hp, 5, 'Reanimation should not switch the original opponent to Wild Bunch');
  assert.strictEqual(mephisto.hp, 12, 'The same Soul Siphon block should stop both Reanimation attacks, but only heal once');
  assert.ok(
    state.battleLog.some(entry => entry.msg.includes('對手 梅菲斯托 打出：[無動作]')),
    'Reanimation second activation should keep Mephisto as the no-action opponent',
  );
}

function assertFeySummoningCardsFlipAndUseNewAction(GameEngine) {
  const state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-04', 'FEY-04'];
  state.cpu.fightDeck = ['MEP-01', 'MEP-04'];

  const fey = state.player.fighters.find(f => f.id === 'FEY');
  const golem = state.player.fighters.find(f => f.id === 'GOLEM');
  const mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  fey.power = 1;
  golem.power = 1;
  mephisto.hp = 13;
  mephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();
  assert.ok(fey.feyCardsFlipped.includes('FEY-04'), 'Redcap summoning card should flip after a successful block');
  assert.strictEqual(mephisto.hp, 13, 'The flipped Redcap action should not resolve on the same turn it flips');

  GameEngine.resolveTurn();
  assert.strictEqual(mephisto.hp, 11, 'The next Redcap play should use the flipped action: Fey and partner attack');
}

function assertReanimationAppliesToPartnerCards(GameEngine) {
  const state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-04'];
  state.cpu.fightDeck = ['MEP-04'];

  const fey = state.player.fighters.find(f => f.id === 'FEY');
  const golem = state.player.fighters.find(f => f.id === 'GOLEM');
  const mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  fey.power = 1;
  golem.power = 2;
  golem.golemReanimationActive = true;
  fey.feyCardsFlipped = ['FEY-04'];
  mephisto.hp = 13;
  mephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();

  assert.strictEqual(mephisto.hp, 7, 'Reanimation should activate the flipped Redcap card twice, for 6 total damage');
  assert.strictEqual(golem.golemReanimationActive, false, 'Reanimation should be consumed by the next team card');
}

function assertFeySpiritCardsResolve(GameEngine) {
  let state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-08'];
  state.cpu.fightDeck = ['MEP-04'];

  let fey = state.player.fighters.find(f => f.id === 'FEY');
  let mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  fey.power = 1;
  fey.feySpirits = 3;
  mephisto.hp = 13;

  GameEngine.resolveTurn();
  assert.strictEqual(mephisto.hp, 9, 'Spirit Storm should attack with Fey power plus spirits');

  state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-05'];
  state.cpu.fightDeck = ['MEP-04'];

  fey = state.player.fighters.find(f => f.id === 'FEY');
  const golem = state.player.fighters.find(f => f.id === 'GOLEM');

  fey.feySpirits = 2;
  golem.hp = 10;

  GameEngine.resolveTurn();
  assert.strictEqual(golem.hp, 14, 'Fairy Ring should heal partner by 2 HP per spirit');
}

function assertFeySpiritCardsUseTurnStartSpiritCount(GameEngine) {
  const state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-08'];
  state.cpu.fightDeck = ['MEP-01'];

  const fey = state.player.fighters.find(f => f.id === 'FEY');
  const golem = state.player.fighters.find(f => f.id === 'GOLEM');
  const mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  fey.power = 0;
  fey.hp = 1;
  fey.maxHp = 3;
  fey.feyHpTracks[0] = 1;
  fey.feySpirits = 1;
  golem.golemReanimationActive = true;
  mephisto.hp = 13;
  mephisto.power = 2;
  mephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();

  assert.strictEqual(fey.feySpirits, 2, 'Fey should gain a spirit after becoming a spirit during the turn');
  assert.strictEqual(mephisto.hp, 11, 'Reanimated Spirit Storm should still use the spirit count from the start of the turn');
}

function assertFeyInitialCharacterSelection(GameEngine) {
  const cases = [
    { index: 0, hp: 3, feyPower: 0, partnerPower: 2 },
    { index: 1, hp: 4, feyPower: 0, partnerPower: 2 },
    { index: 2, hp: 5, feyPower: 1, partnerPower: 1 },
  ];

  for (const testCase of cases) {
    const state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', testCase.index);
    const fey = state.player.fighters.find(f => f.id === 'FEY');
    const golem = state.player.fighters.find(f => f.id === 'GOLEM');

    assert.strictEqual(fey.feyActiveCharacter, testCase.index, 'Fey should keep the selected starting character');
    assert.strictEqual(fey.hp, testCase.hp, 'Fey starting HP should match the selected character track');
    assert.strictEqual(fey.maxHp, testCase.hp, 'Fey max HP should match the selected character track');
    assert.strictEqual(fey.power, testCase.feyPower, 'Fey start-space power should use the selected track icon');
    assert.strictEqual(golem.power, testCase.partnerPower, 'Fey partner start-space power should use the selected track icon');
    assert.deepStrictEqual(Array.from(fey.feyHpTracks), [3, 4, 5], 'Fey should keep all three character tracks before anyone becomes a spirit');
    assert.strictEqual(fey.feySpirits, 1, 'Fey should begin with 1 spirit');
  }
}

function assertWildBunchInitialPartnerPower(GameEngine) {
  let state = GameEngine.initGame(['WILD', 'MEPHISTO'], ['GOLEM', 'FEY'], 'NORMAL', 0);
  let wild = state.player.fighters.find(f => f.id === 'WILD');
  let mephisto = state.player.fighters.find(f => f.id === 'MEPHISTO');

  assert.strictEqual(wild.power, 1, 'Wild Bunch should keep its printed starting power');
  assert.strictEqual(mephisto.power, 2, 'Wild Bunch board setup should give its partner 1 starting power');

  state = GameEngine.initGame(['MEPHISTO', 'WILD'], ['GOLEM', 'FEY'], 'NORMAL', 0);
  wild = state.player.fighters.find(f => f.id === 'WILD');
  mephisto = state.player.fighters.find(f => f.id === 'MEPHISTO');

  assert.strictEqual(wild.power, 1, 'Wild Bunch setup should work when Wild Bunch is the second fighter');
  assert.strictEqual(mephisto.power, 2, 'Wild Bunch should give 1 power to the teammate regardless of order');
}

function assertFeySpiritTransitionAndRespawn(GameEngine) {
  const state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-05'];
  state.cpu.fightDeck = ['MEP-01'];

  const fey = state.player.fighters.find(f => f.id === 'FEY');
  const golem = state.player.fighters.find(f => f.id === 'GOLEM');
  const mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  fey.hp = 1;
  fey.maxHp = 3;
  fey.feyHpTracks[0] = 1;
  mephisto.power = 2;
  mephisto.serpentVisible = 'BLACK';

  const result = GameEngine.resolveTurn();

  assert.strictEqual(result.feyRespawn, 'PLAYER', 'Fey should choose a new character after the active character becomes a spirit');
  assert.strictEqual(fey.feySpirits, 2, 'Fey spirits should advance when a character becomes a spirit');
  assert.deepStrictEqual(Array.from(fey.feyHpTracks), [0, 4, 5], 'The defeated Fey character should be marked as a spirit and unavailable');
  assert.deepStrictEqual(Array.from(GameEngine.getAvailableFeyCharacters('PLAYER').map(c => c.index)), [1, 2], 'Only non-spirit Fey characters should be selectable');

  GameEngine.respawnFeyCharacter('PLAYER', 1);

  assert.strictEqual(fey.feyActiveCharacter, 1, 'Fey respawn should switch to the chosen character');
  assert.strictEqual(fey.hp, 4, 'Leshi should enter on its 4 HP start space');
  assert.strictEqual(fey.maxHp, 4, 'Leshi max HP should be 4');
  assert.strictEqual(fey.feySpirits, 2, 'Choosing a new Fey character should not advance spirits a second time');
  assert.strictEqual(golem.power, 3, 'Leshi start space should give the partner 1 power');
}

function assertFeySpecialLossCondition(GameEngine) {
  let state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 2);
  state.player.fightDeck = ['FEY-01'];
  state.cpu.fightDeck = ['MEP-01'];

  let fey = state.player.fighters.find(f => f.id === 'FEY');
  let mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  fey.feyActiveCharacter = 2;
  fey.feyHpTracks = [0, 0, 1];
  fey.feySpirits = 3;
  fey.hp = 1;
  fey.maxHp = 5;
  mephisto.power = 2;
  mephisto.serpentVisible = 'BLACK';

  let result = GameEngine.resolveTurn();

  assert.notStrictEqual(result.ko, true, 'Fey should not be KO if the final character becomes a spirit on the same turn All Legends Must Pass is played');
  assert.strictEqual(fey.feySpirits, 4, 'Fey should reach 4 spirits after the final character becomes a spirit');
  assert.deepStrictEqual(Array.from(fey.feyHpTracks), [0, 0, 0], 'All Fey characters should now be spirits');

  state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-01'];
  state.cpu.fightDeck = ['MEP-04'];
  fey = state.player.fighters.find(f => f.id === 'FEY');
  fey.feyActiveCharacter = 0;
  fey.feyHpTracks = [0, 0, 0];
  fey.feySpirits = 4;
  fey.hp = 0;

  result = GameEngine.resolveTurn();

  assert.strictEqual(result.ko, true, 'All Legends Must Pass should KO Fey when all characters were spirits at the start of the turn');
  assert.strictEqual(result.result.winner, 'CPU', 'Player Fey special loss should award the fight to CPU');

  state = GameEngine.initGame(['FEY', 'GOLEM'], ['MAMAN', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-01'];
  state.cpu.fightDeck = ['MAM-07'];
  fey = state.player.fighters.find(f => f.id === 'FEY');
  fey.feyActiveCharacter = 0;
  fey.feyHpTracks = [0, 0, 0];
  fey.feySpirits = 4;
  fey.hp = 0;

  result = GameEngine.resolveTurn();

  assert.notStrictEqual(result.ko, true, 'Canceled All Legends Must Pass should not KO Fey');
}

function assertDirectDamageBypassesGolemProtection(GameEngine) {
  const state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-01'];
  state.cpu.fightDeck = ['MEP-05'];

  const fey = state.player.fighters.find(f => f.id === 'FEY');
  const golem = state.player.fighters.find(f => f.id === 'GOLEM');

  fey.hp = 5;
  fey.maxHp = 5;
  fey.golemProtectToken = true;
  golem.golemProtectToken = false;

  GameEngine.resolveTurn();

  assert.strictEqual(fey.hp, 1, 'Fury of the Damned should deal 4 direct damage through Golem protection');
  assert.strictEqual(fey.golemProtectToken, true, 'Golem protection should not be spent by direct damage');
  assert.strictEqual(golem.golemProtectToken, false, 'Golem should not take back the token from direct damage');
}

function assertFuryOfTheDamnedRequiresStartingCard(GameEngine) {
  const state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-05'];
  state.cpu.fightDeck = ['MEP-05'];

  const fey = state.player.fighters.find(f => f.id === 'FEY');

  fey.hp = 3;
  fey.maxHp = 3;
  fey.feyHpTracks[0] = 3;

  GameEngine.resolveTurn();

  assert.strictEqual(fey.hp, 3, 'Fury of the Damned should not trigger unless the opponent played a starting card');
}

function assertWildGatlingGunIsAnAttack(GameEngine) {
  let state = GameEngine.initGame(['WILD', 'MEPHISTO'], ['MEPHISTO', 'GOLEM'], 'NORMAL', 0);
  state.player.fightDeck = ['WIL-07'];
  state.cpu.fightDeck = ['MEP-04'];

  let wild = state.player.fighters.find(f => f.id === 'WILD');
  let cpuMephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');
  let cpuGolem = state.cpu.fighters.find(f => f.id === 'GOLEM');

  wild.power = 2;
  wild.hp = 5;
  wild.hasSheriffToken = true;
  cpuMephisto.hp = 13;
  cpuGolem.hp = 25;

  GameEngine.resolveTurn();

  assert.strictEqual(cpuMephisto.hp, 11, 'Gatling Gun should attack the active opponent for Wild Bunch power');
  assert.strictEqual(cpuGolem.hp, 23, 'Gatling Gun should attack the opponent partner for Wild Bunch power');
  assert.strictEqual(wild.hp, 4, 'Gatling Gun should deal 1 direct damage to Wild Bunch after a successful attack');

  state = GameEngine.initGame(['WILD', 'MEPHISTO'], ['MEPHISTO', 'GOLEM'], 'NORMAL', 0);
  state.player.fightDeck = ['WIL-07'];
  state.cpu.fightDeck = ['MEP-06'];

  wild = state.player.fighters.find(f => f.id === 'WILD');
  cpuMephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');
  cpuGolem = state.cpu.fighters.find(f => f.id === 'GOLEM');

  wild.power = 2;
  wild.hp = 5;
  wild.hasSheriffToken = true;
  cpuMephisto.hp = 13;
  cpuGolem.hp = 25;

  GameEngine.resolveTurn();

  assert.strictEqual(cpuMephisto.hp, 13, 'Blocked Gatling Gun should not damage the active opponent');
  assert.strictEqual(cpuGolem.hp, 25, 'Blocked Gatling Gun should not damage the opponent partner');
  assert.strictEqual(wild.hp, 5, 'Blocked Gatling Gun should not trigger success self-damage');
}

function assertShangoLightningStrikeHitsAllOtherFighters(GameEngine) {
  const state = GameEngine.initGame(['SHANGO', 'JOAN'], ['MEPHISTO', 'MORDRED'], 'NORMAL', 0);
  state.player.fightDeck = ['SHA-05'];
  state.cpu.fightDeck = ['MEP-04'];

  const shango = state.player.fighters.find(f => f.id === 'SHANGO');
  const joan = state.player.fighters.find(f => f.id === 'JOAN');
  const mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');
  const mordred = state.cpu.fighters.find(f => f.id === 'MORDRED');

  shango.power = 2;
  joan.hp = 18;
  joan.aflameTokens = 1;
  mephisto.hp = 13;
  mephisto.aflameTokens = 2;
  mordred.hp = 19;
  mordred.aflameTokens = 3;

  GameEngine.resolveTurn();

  assert.strictEqual(joan.hp, 15, 'Lightning Strike should hit Shango partner with power plus that partner aflame tokens');
  assert.strictEqual(mephisto.hp, 9, 'Lightning Strike should hit the active opponent with power plus target aflame tokens');
  assert.strictEqual(mordred.hp, 14, 'Lightning Strike should hit the opponent partner with power plus target aflame tokens');
}

function assertBribeTakesSheriffTokenFromOpponentPartner(GameEngine) {
  const state = GameEngine.initGame(['FEY', 'GOLEM'], ['WILD', 'MEPHISTO'], 'NORMAL', 0);
  state.player.fightDeck = ['GOL-02'];
  state.cpu.fightDeck = ['WIL-03'];

  const fey = state.player.fighters.find(f => f.id === 'FEY');
  const golem = state.player.fighters.find(f => f.id === 'GOLEM');
  const wild = state.cpu.fighters.find(f => f.id === 'WILD');

  fey.hasSheriffToken = true;
  wild.hasSheriffToken = false;
  fey.golemProtectToken = true;
  golem.golemProtectToken = false;
  golem.power = 2;
  wild.hp = 5;

  GameEngine.resolveTurn();

  assert.strictEqual(fey.hasSheriffToken, false, 'Bribe should remove the Sheriff token from the opponent partner');
  assert.strictEqual(wild.hasSheriffToken, true, 'Bribe should give the Sheriff token to Wild Bunch after a successful block');
  assert.strictEqual(wild.hp, 5, 'Bribe should block the incoming attack');
}

function assertCorruptedLawmanRecoversSheriffTokenFromOpponentPartner(GameEngine) {
  const state = GameEngine.initGame(['JOAN', 'MILADY'], ['WILD', 'SHANGO'], 'NORMAL', 0);
  state.player.fightDeck = ['JOAN-06'];
  state.cpu.fightDeck = ['WIL-01'];

  const joan = state.player.fighters.find(f => f.id === 'JOAN');
  const milady = state.player.fighters.find(f => f.id === 'MILADY');
  const wild = state.cpu.fighters.find(f => f.id === 'WILD');

  joan.hasSheriffToken = false;
  milady.hasSheriffToken = true;
  milady.power = 2;
  wild.hasSheriffToken = false;
  wild.power = 1;

  GameEngine.resolveTurn();

  assert.strictEqual(milady.hasSheriffToken, false, 'Corrupted Lawman should remove the Sheriff token from the opponent partner');
  assert.strictEqual(wild.hasSheriffToken, true, 'Corrupted Lawman should return the Sheriff token to Wild Bunch');
  assert.strictEqual(milady.power, 3, 'The opponent who had the Sheriff token should gain 1 power');
  assert.strictEqual(wild.power, 2, 'Wild Bunch should gain 1 power after taking back the Sheriff token');
}

function assertBodvarSpiritTranceOnlyAppliesThisTurn(GameEngine) {
  const state = GameEngine.initGame(['BODVAR', 'WONG'], ['MAMAN', 'SHANGO'], 'NORMAL', 0);
  state.player.fightDeck = ['BODVAR-02', 'BODVAR-07'];
  state.cpu.fightDeck = ['MAM-01', 'MAM-01'];

  const bodvar = state.player.fighters.find(f => f.id === 'BODVAR');
  const maman = state.cpu.fighters.find(f => f.id === 'MAMAN');

  bodvar.hp = 15;
  bodvar.power = 3;
  bodvar.rageLevel = 6;
  maman.power = 1;

  GameEngine.resolveTurn();

  assert.strictEqual(bodvar.power, 5, 'Spirit Trance should grant Bödvar 2 power immediately');
  assert.strictEqual(bodvar.hp, 12, 'Spirit Trance should apply the 2 direct damage penalty on the same turn Bödvar is attacked');
  assert.strictEqual(bodvar.spiritTranceActive, false, 'Spirit Trance should not remain active after the turn resolves');

  const logCountAfterSpiritTrance = state.battleLog.length;

  GameEngine.resolveTurn();

  const laterSpiritTranceDamage = state.battleLog
    .slice(logCountAfterSpiritTrance)
    .filter(entry => entry.msg.includes('靈體恍惚狀態，受到攻擊產生 2 點額外直接傷害'))
    .length;

  assert.strictEqual(laterSpiritTranceDamage, 0, 'Spirit Trance should not deal extra direct damage on a later block turn');
  assert.strictEqual(bodvar.rageLevel, 7, 'Transformation Rune should add rage after a successful block');
  assert.strictEqual(bodvar.isTransformed, true, 'Bödvar should transform when the successful block raises rage to 7');
}

function assertChingAttackDetectionUsesCurrentFleet(GAME_DATA) {
  assert.strictEqual(GAME_DATA.cardHasAttack('CHING-01', { ships: 7 }), true, 'Sea Terror should count as an attack at 0-7 ships');
  assert.strictEqual(GAME_DATA.cardHasAttack('CHING-01', { ships: 8 }), false, 'Sea Terror should not count as an attack at 8-15 ships');
  assert.strictEqual(GAME_DATA.cardHasAttack('CHING-01', { ships: 20 }), false, 'Sea Terror at 20 ships is direct damage, not an attack');
}

function assertSeaTerrorUsesCurrentFleetBeforeGain(GameEngine) {
  let state = GameEngine.initGame(['CHING', 'GOLEM'], ['MEPHISTO', 'MORDRED'], 'NORMAL', 0);
  state.player.fightDeck = ['CHING-01'];
  state.cpu.fightDeck = ['MEP-04'];

  let ching = state.player.fighters.find(f => f.id === 'CHING');
  let mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  ching.ships = 7;
  ching.power = 2;
  mephisto.hp = 13;

  GameEngine.resolveTurn();

  assert.strictEqual(ching.ships, 8, 'Sea Terror should gain 1 ship after resolving the 0-7 tier');
  assert.strictEqual(mephisto.hp, 11, 'Sea Terror should attack when the current fleet count is 7 before gaining a ship');

  state = GameEngine.initGame(['CHING', 'GOLEM'], ['MEPHISTO', 'MORDRED'], 'NORMAL', 0);
  state.player.fightDeck = ['CHING-01'];
  state.cpu.fightDeck = ['MEP-04'];

  ching = state.player.fighters.find(f => f.id === 'CHING');
  mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  ching.ships = 8;
  ching.hp = 10;
  ching.power = 2;
  mephisto.hp = 13;

  GameEngine.resolveTurn();

  assert.strictEqual(ching.ships, 9, 'Sea Terror should gain 1 ship after resolving the 8-15 tier');
  assert.strictEqual(ching.hp, 12, 'Sea Terror should heal when the current fleet count is 8 before gaining a ship');
  assert.strictEqual(mephisto.hp, 13, 'Sea Terror should not attack when the current fleet count is 8');

  state = GameEngine.initGame(['CHING', 'GOLEM'], ['MEPHISTO', 'MORDRED'], 'NORMAL', 0);
  state.player.fightDeck = ['CHING-01'];
  state.cpu.fightDeck = ['MEP-04'];

  ching = state.player.fighters.find(f => f.id === 'CHING');
  mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');
  const mordred = state.cpu.fighters.find(f => f.id === 'MORDRED');

  ching.ships = 20;
  mephisto.hp = 13;
  mordred.hp = 19;

  GameEngine.resolveTurn();

  assert.strictEqual(ching.ships, 1, 'Sea Terror should reset from 20 ships, then gain exactly 1 ship at the end');
  assert.strictEqual(mephisto.hp, 1, 'Sea Terror at 20 ships should reduce the active opponent to 1 HP');
  assert.strictEqual(mordred.hp, 1, 'Sea Terror at 20 ships should reduce the opponent partner to 1 HP');
}

function assertRedFlagRevengePartnerAttackFleetGate(GameEngine) {
  let state = GameEngine.initGame(['CHING', 'GOLEM'], ['MEPHISTO', 'MORDRED'], 'NORMAL', 0);
  state.player.fightDeck = ['CHING-05'];
  state.cpu.fightDeck = ['MEP-04'];

  let ching = state.player.fighters.find(f => f.id === 'CHING');
  let golem = state.player.fighters.find(f => f.id === 'GOLEM');
  let mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');
  let mordred = state.cpu.fighters.find(f => f.id === 'MORDRED');

  ching.ships = 2;
  ching.power = 2;
  golem.power = 3;
  mephisto.hp = 13;
  mordred.hp = 19;

  GameEngine.resolveTurn();

  assert.strictEqual(mephisto.hp, 11, 'Red Flag Revenge should only use Ching Shih attack outside the 8-15 fleet tier');
  assert.strictEqual(mordred.hp, 19, 'Red Flag Revenge should not make the partner attack at 2 ships');

  state = GameEngine.initGame(['CHING', 'GOLEM'], ['MEPHISTO', 'MORDRED'], 'NORMAL', 0);
  state.player.fightDeck = ['CHING-05'];
  state.cpu.fightDeck = ['MEP-04'];

  ching = state.player.fighters.find(f => f.id === 'CHING');
  golem = state.player.fighters.find(f => f.id === 'GOLEM');
  mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');
  mordred = state.cpu.fighters.find(f => f.id === 'MORDRED');

  ching.ships = 8;
  ching.power = 2;
  golem.power = 3;
  mephisto.hp = 13;
  mordred.hp = 19;

  GameEngine.resolveTurn();

  assert.strictEqual(mephisto.hp, 8, 'Red Flag Revenge should add the partner attack at 8 ships');
  assert.strictEqual(mordred.hp, 19, 'Red Flag Revenge partner attack should still target the active opponent');
}

function assertHealthTrackIconsResolve(GameEngine) {
  let state = GameEngine.initGame(['GOLEM', 'FEY'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['GOL-04'];
  state.cpu.fightDeck = ['MEP-01'];

  let golem = state.player.fighters.find(f => f.id === 'GOLEM');
  let mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  golem.hp = 21;
  golem.power = 1;
  mephisto.power = 2;
  mephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();

  assert.strictEqual(golem.hp, 19, 'Golem should move from 21 to 19');
  assert.strictEqual(golem.power, 2, 'Golem should gain 1 power when crossing 20 downward');

  for (const testCase of [
    { oldHp: 19, iconHp: 20 },
    { oldHp: 14, iconHp: 15 },
    { oldHp: 9, iconHp: 10 },
  ]) {
    state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
    state.player.fightDeck = ['FEY-05'];
    state.cpu.fightDeck = ['MEP-04'];

    const fey = state.player.fighters.find(f => f.id === 'FEY');
    golem = state.player.fighters.find(f => f.id === 'GOLEM');

    fey.feySpirits = 1;
    golem.hp = testCase.oldHp;
    golem.power = 1;

    GameEngine.resolveTurn();

    assert.strictEqual(golem.power, 2, `Golem should gain 1 power when healing across ${testCase.iconHp}`);
  }

  state = GameEngine.initGame(['GOLEM', 'FEY'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['GOL-04'];
  state.cpu.fightDeck = ['MEP-01'];

  golem = state.player.fighters.find(f => f.id === 'GOLEM');
  mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  golem.hp = 21;
  golem.power = 1;
  mephisto.power = 12;
  mephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();

  assert.strictEqual(golem.hp, 9, 'Golem should move from 21 to 9 after 12 damage');
  assert.strictEqual(golem.power, 4, 'Golem should trigger 20, 15, and 10 when crossing multiple icons');

  for (const testCase of [
    { index: 0, maxHp: 3, expectedFeyPower: 0, expectedPartnerPower: 2 },
    { index: 1, maxHp: 4, expectedFeyPower: 0, expectedPartnerPower: 2 },
    { index: 2, maxHp: 5, expectedFeyPower: 1, expectedPartnerPower: 1 },
  ]) {
    state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', testCase.index);
    state.player.fightDeck = ['FEY-10'];
    state.cpu.fightDeck = ['MEP-04'];

    const fey = state.player.fighters.find(f => f.id === 'FEY');
    golem = state.player.fighters.find(f => f.id === 'GOLEM');

    fey.feyCardsFlipped = ['FEY-10'];
    fey.hp = testCase.maxHp - 1;
    fey.maxHp = testCase.maxHp;
    fey.feyHpTracks[testCase.index] = testCase.maxHp - 1;
    fey.power = 0;
    golem.power = 1;

    GameEngine.resolveTurn();

    assert.strictEqual(fey.hp, testCase.maxHp, 'Fey should heal back to the selected top space');
    assert.strictEqual(fey.power, testCase.expectedFeyPower, 'Fey top-space power should trigger for Green Man only');
    assert.strictEqual(golem.power, testCase.expectedPartnerPower, 'Fey top-space partner power should trigger for Redcap and Leshi');
  }

  state = GameEngine.initGame(['MEPHISTO', 'WILD'], ['GOLEM', 'FEY'], 'NORMAL', 0);
  state.player.fightDeck = ['MEP-04'];
  state.cpu.fightDeck = ['GOL-06'];

  mephisto = state.player.fighters.find(f => f.id === 'MEPHISTO');
  const cpuGolem = state.cpu.fighters.find(f => f.id === 'GOLEM');

  mephisto.hp = 9;
  mephisto.serpentVisible = 'BLACK';
  cpuGolem.power = 1;

  GameEngine.resolveTurn();

  assert.strictEqual(mephisto.hp, 8, 'Mephisto should move down to 8');
  assert.strictEqual(mephisto.serpentVisible, 'WHITE', 'Mephisto should flip serpent token when crossing 8 downward');

  state = GameEngine.initGame(['MEPHISTO', 'WILD'], ['FEY', 'GOLEM'], 'NORMAL', 0);
  state.player.fightDeck = ['MEP-07'];
  state.cpu.fightDeck = ['FEY-05'];

  mephisto = state.player.fighters.find(f => f.id === 'MEPHISTO');
  mephisto.hp = 7;
  mephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();

  assert.strictEqual(mephisto.hp, 8, 'Mephisto should heal up to 8');
  assert.strictEqual(mephisto.serpentVisible, 'WHITE', 'Mephisto should flip serpent token when crossing 8 upward');

  state = GameEngine.initGame(['MILADY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['MIL-02'];
  state.cpu.fightDeck = ['MEP-01'];

  let milady = state.player.fighters.find(f => f.id === 'MILADY');
  mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  milady.hp = 13;
  milady.power = 0;
  milady.plantedSchemes = [{ type: 'SCHEME_GAIN_2_POWER' }];
  mephisto.power = 1;
  mephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();

  assert.strictEqual(milady.hp, 12, 'Milady should move down to 12');
  assert.strictEqual(milady.power, 2, 'Milady should unleash a scheme when crossing 12 downward');
  assert.strictEqual(milady.plantedSchemes.length, 0, 'Milady health-track scheme should be consumed');

  state = GameEngine.initGame(['MILADY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['MIL-05'];
  state.cpu.fightDeck = ['MEP-04'];

  milady = state.player.fighters.find(f => f.id === 'MILADY');
  milady.hp = 11;
  milady.power = 0;
  milady.plantedSchemes = [{ type: 'SCHEME_GAIN_2_POWER' }];

  GameEngine.resolveTurn();

  assert.strictEqual(milady.hp, 13, 'Milady should heal through 12');
  assert.strictEqual(milady.power, 2, 'Milady should unleash a scheme when crossing 12 upward');
}

function assertReanimationRuleDetails(GameEngine) {
  let state = GameEngine.initGame(['GOLEM', 'FEY'], ['WILD', 'MEPHISTO'], 'NORMAL', 0);
  state.player.fightDeck = ['GOL-06'];
  state.cpu.fightDeck = ['WIL-10'];

  let golem = state.player.fighters.find(f => f.id === 'GOLEM');
  let wild = state.cpu.fighters.find(f => f.id === 'WILD');

  golem.power = 3;
  golem.golemReanimationActive = true;
  wild.hp = 5;

  GameEngine.resolveTurn();

  assert.strictEqual(wild.hp, 3, 'Reanimated attacks should resolve as two separate attacks against Wild Bunch stop spaces');

  state = GameEngine.initGame(['FEY', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['FEY-04'];
  state.cpu.fightDeck = ['MEP-01'];

  let fey = state.player.fighters.find(f => f.id === 'FEY');
  golem = state.player.fighters.find(f => f.id === 'GOLEM');
  let mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  fey.power = 1;
  golem.power = 2;
  golem.golemReanimationActive = true;
  mephisto.hp = 13;
  mephisto.power = 1;
  mephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();

  assert.ok(fey.feyCardsFlipped.includes('FEY-04'), 'First reanimated Redcap activation should flip the summon card after a successful block');
  assert.strictEqual(mephisto.hp, 10, 'Second reanimated Redcap activation should immediately use the flipped attack');

  state = GameEngine.initGame(['MEPHISTO', 'GOLEM'], ['GOLEM', 'FEY'], 'NORMAL', 0);
  state.player.fightDeck = ['MEP-06'];
  state.cpu.fightDeck = ['GOL-06'];

  mephisto = state.player.fighters.find(f => f.id === 'MEPHISTO');
  golem = state.player.fighters.find(f => f.id === 'GOLEM');
  const cpuGolem = state.cpu.fighters.find(f => f.id === 'GOLEM');

  mephisto.hp = 5;
  golem.golemReanimationActive = true;
  cpuGolem.power = 2;

  GameEngine.resolveTurn();

  assert.strictEqual(mephisto.hp, 9, 'A reanimated successful block should apply the block reward twice');

  state = GameEngine.initGame(['GOLEM', 'FEY'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['GOL-02'];
  state.cpu.fightDeck = ['MEP-04'];

  golem = state.player.fighters.find(f => f.id === 'GOLEM');
  fey = state.player.fighters.find(f => f.id === 'FEY');
  mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  golem.power = 2;
  golem.hp = 25;
  golem.golemReanimationActive = true;
  golem.golemProtectToken = true;
  fey.golemProtectToken = false;
  mephisto.hp = 13;

  GameEngine.resolveTurn();

  assert.strictEqual(fey.golemProtectToken, true, 'Protect the Innocent first activation should pass the token to the partner');
  assert.strictEqual(golem.hp, 22, 'Protect the Innocent first activation should deal 3 direct damage to Golem');
  assert.strictEqual(mephisto.hp, 11, 'Protect the Innocent second activation should see the updated token state and attack');

  state = GameEngine.initGame(['MORDRED', 'GOLEM'], ['MEPHISTO', 'WILD'], 'NORMAL', 0);
  state.player.fightDeck = ['MOR-01'];
  state.cpu.fightDeck = ['MEP-04'];

  const mordred = state.player.fighters.find(f => f.id === 'MORDRED');
  golem = state.player.fighters.find(f => f.id === 'GOLEM');
  mephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  mordred.power = 7;
  golem.golemReanimationActive = true;
  mephisto.hp = 13;

  GameEngine.resolveTurn();

  assert.strictEqual(mordred.power, 9, 'Reanimation should use power gained on the first activation before resolving the second');
  assert.strictEqual(mephisto.hp, 5, 'Mordred should attack on the second activation after reaching 8 power');
}

function assertWildBunchStopSpaces(GameEngine) {
  let state = GameEngine.initGame(['WILD', 'MEPHISTO'], ['MEPHISTO', 'GOLEM'], 'NORMAL', 0);
  state.player.fightDeck = ['WIL-08'];
  state.cpu.fightDeck = ['MEP-01'];

  let wild = state.player.fighters.find(f => f.id === 'WILD');
  let cpuMephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  wild.hp = 5;
  cpuMephisto.power = 3;
  cpuMephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();

  assert.deepStrictEqual(Array.from(wild.stopSpaces), [1, 2, 3, 4, 5], 'Wild Bunch should have every HP space marked as a stop space');
  assert.strictEqual(wild.hp, 4, 'Wild Bunch should only move down to the next stop space when taking 3 attack damage');

  state = GameEngine.initGame(['WILD', 'MEPHISTO'], ['MEPHISTO', 'GOLEM'], 'NORMAL', 0);
  state.player.fightDeck = ['WIL-10'];
  state.cpu.fightDeck = ['MEP-01'];

  wild = state.player.fighters.find(f => f.id === 'WILD');
  cpuMephisto = state.cpu.fighters.find(f => f.id === 'MEPHISTO');

  wild.hp = 5;
  cpuMephisto.power = 3;
  cpuMephisto.serpentVisible = 'BLACK';

  GameEngine.resolveTurn();

  assert.strictEqual(wild.hp, 4, 'Wild Bunch simultaneous damage and healing should use net movement, then stop at the next stop space');

  state = GameEngine.initGame(['WILD', 'MEPHISTO'], ['MEPHISTO', 'GOLEM'], 'NORMAL', 0);
  state.player.fightDeck = ['WIL-01'];
  state.cpu.fightDeck = ['MEP-05'];

  wild = state.player.fighters.find(f => f.id === 'WILD');
  wild.hp = 5;

  GameEngine.resolveTurn();

  assert.strictEqual(wild.hp, 4, 'Wild Bunch should also stop direct damage at the next stop space');
}

function main() {
  const { GAME_DATA, GameEngine, AIEngine } = loadBrowserScripts();
  assertDataIntegrity(GAME_DATA);
  playRecommendedGameSmoke(GAME_DATA, GameEngine, AIEngine);
  assertReanimationKeepsOriginalOpponent(GameEngine);
  assertFeySummoningCardsFlipAndUseNewAction(GameEngine);
  assertReanimationAppliesToPartnerCards(GameEngine);
  assertFeySpiritCardsResolve(GameEngine);
  assertFeySpiritCardsUseTurnStartSpiritCount(GameEngine);
  assertFeyInitialCharacterSelection(GameEngine);
  assertWildBunchInitialPartnerPower(GameEngine);
  assertFeySpiritTransitionAndRespawn(GameEngine);
  assertFeySpecialLossCondition(GameEngine);
  assertDirectDamageBypassesGolemProtection(GameEngine);
  assertFuryOfTheDamnedRequiresStartingCard(GameEngine);
  assertWildGatlingGunIsAnAttack(GameEngine);
  assertShangoLightningStrikeHitsAllOtherFighters(GameEngine);
  assertBribeTakesSheriffTokenFromOpponentPartner(GameEngine);
  assertCorruptedLawmanRecoversSheriffTokenFromOpponentPartner(GameEngine);
  assertBodvarSpiritTranceOnlyAppliesThisTurn(GameEngine);
  assertChingAttackDetectionUsesCurrentFleet(GAME_DATA);
  assertSeaTerrorUsesCurrentFleetBeforeGain(GameEngine);
  assertRedFlagRevengePartnerAttackFleetGate(GameEngine);
  assertHealthTrackIconsResolve(GameEngine);
  assertReanimationRuleDetails(GameEngine);
  assertWildBunchStopSpaces(GameEngine);
  console.log('Smoke test passed');
}

main();
