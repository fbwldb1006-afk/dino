
<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>DINO HUNTER</title>

<style>
* {
  box-sizing: border-box;
}

body {
  margin: 0;
  padding: 20px;
  background: #101820;
  color: white;
  font-family: Arial, sans-serif;
}

.game {
  max-width: 1000px;
  margin: auto;
}

header {
  text-align: center;
  margin-bottom: 18px;
}

h1 {
  color: #a8e063;
  letter-spacing: 3px;
  margin-bottom: 5px;
}

header p {
  color: #cbd5d1;
}

.menu, .status, footer {
  display: flex;
  justify-content: center;
  align-items: center;
  flex-wrap: wrap;
  gap: 12px;
  padding: 14px;
  background: #1d2b32;
}

.menu {
  border-radius: 12px 12px 0 0;
}

select, button {
  padding: 10px 14px;
  border: none;
  border-radius: 7px;
  font-size: 15px;
}

select {
  background: #e8eee9;
}

button {
  background: #8bc34a;
  color: #10200a;
  font-weight: bold;
  cursor: pointer;
}

button:hover {
  background: #b4e879;
}

.status {
  background: #263a3c;
  justify-content: space-around;
}

.status strong {
  color: #b5ed71;
  margin-left: 5px;
}

#message {
  color: #ffe58a;
  font-size: 14px;
}

.canvas-wrap {
  position: relative;
  width: 100%;
  overflow: hidden;
  line-height: 0;
  background: #263b32;
}

canvas {
  width: 100%;
  height: auto;
  display: block;
  cursor: none;
}

#reloadMessage {
  position: absolute;
  top: 45%;
  left: 50%;
  transform: translate(-50%, -50%);
  color: white;
  font-size: 25px;
  font-weight: bold;
  text-shadow: 2px 2px 5px black;
  pointer-events: none;
}

footer {
  border-radius: 0 0 12px 12px;
  color: #cbd5d1;
  font-size: 13px;
}

@media(max-width:600px) {
  body { padding: 8px; }
  .status { font-size: 12px; }
  footer { font-size: 11px; }
}
</style>
</head>

<body>
<div class="game">

<header>
  <h1>🦖 DINO HUNTER</h1>
  <p>공룡이 살아 숨 쉬는 세계를 탐험하자!</p>
</header>

<section class="menu">
  <label for="field">필드</label>
  <select id="field">
    <option value="grassland">초원</option>
    <option value="desert">사막</option>
    <option value="jungle">열대우림</option>
    <option value="snow">설원</option>
  </select>

  <label for="difficulty">난이도</label>
  <select id="difficulty">
    <option value="easy">하</option>
    <option value="normal" selected>중</option>
    <option value="hard">상</option>
  </select>

  <button id="start">게임 시작</button>
</section>

<section class="status">
  <div>점수 <strong id="score">0</strong></div>
  <div>명중 <strong id="hits">0</strong></div>
  <div>탄약 <strong id="ammo">8 / 8</strong></div>
  <div id="message">게임 시작을 눌러 주세요.</div>
</section>

<div class="canvas-wrap">
  <canvas id="canvas" width="960" height="540"></canvas>
  <div id="reloadMessage"></div>
</div>

<footer>
  <span>마우스 이동: 조준</span>
  <span>마우스 클릭: 발사</span>
  <span>R: 재장전</span>
</footer>

</div>

<script>
const canvas = document.getElementById("canvas");
const ctx = canvas.getContext("2d");

const scoreText = document.getElementById("score");
const hitsText = document.getElementById("hits");
const ammoText = document.getElementById("ammo");
const message = document.getElementById("message");
const reloadMessage = document.getElementById("reloadMessage");

const WIDTH = canvas.width;
const HEIGHT = canvas.height;

let dinosaurs = [];
let explorers = [];
let particles = [];

let score = 0;
let hits = 0;
let ammo = 8;
const maxAmmo = 8;

let playing = false;
let reloading = false;
let lastShot = 0;
let spawnTimer = 0;
let lastTime = 0;

let mouse = {
  x: WIDTH / 2,
  y: HEIGHT / 2
};

const fields = {
  grassland: {
    sky: "#8bc9e8",
    ground: "#6b9d45",
    mountain: "#477c35",
    name: "초원"
  },
  desert: {
    sky: "#f5c77e",
    ground: "#d9aa61",
    mountain: "#b78342",
    name: "사막"
  },
  jungle: {
    sky: "#7bb7a1",
    ground: "#376c45",
    mountain: "#214c36",
    name: "열대우림"
  },
  snow: {
    sky: "#b9d7ed",
    ground: "#e6f1f7",
    mountain: "#a7c7d8",
    name: "설원"
  }
};

const difficulties = {
  easy: {
    spawn: 2.5,
    speed: 0.75,
    carnivoreChance: 0.15
  },
  normal: {
    spawn: 1.8,
    speed: 1,
    carnivoreChance: 0.35
  },
  hard: {
    spawn: 1.2,
    speed: 1.35,
    carnivoreChance: 0.6
  }
};

const dinosaurTypes = [
  {
    name: "브라키오사우루스",
    emoji: "🦕",
    type: "herbivore",
    speed: 35,
    points: 10,
    size: 58
  },
  {
    name: "스테고사우루스",
    emoji: "🦕",
    type: "herbivore",
    speed: 55,
    points: 15,
    size: 48
  },
  {
    name: "트리케라톱스",
    emoji: "🦏",
    type: "herbivore",
    speed: 65,
    points: 20,
    size: 48
  },
  {
    name: "티라노사우루스",
    emoji: "🦖",
    type: "carnivore",
    speed: 110,
    points: 35,
    size: 54
  },
  {
    name: "벨로시랩터",
    emoji: "🦎",
    type: "carnivore",
    speed: 145,
    points: 40,
    size: 42
  }
];

function settings() {
  return difficulties[
    document.getElementById("difficulty").value
  ];
}

function updateStatus() {
  scoreText.textContent = score;
  hitsText.textContent = hits;
  ammoText.textContent = ammo + " / " + maxAmmo;
}

// 배경 그리기
function drawBackground() {
  const field = fields[
    document.getElementById("field").value
  ];

  ctx.fillStyle = field.sky;
  ctx.fillRect(0, 0, WIDTH, HEIGHT);

  // 태양
  ctx.fillStyle = "#fff0a0";
  ctx.beginPath();
  ctx.arc(820, 85, 42, 0, Math.PI * 2);
  ctx.fill();

  // 산
  ctx.fillStyle = field.mountain;
  ctx.beginPath();
  ctx.moveTo(0, 300);
  ctx.lineTo(170, 150);
  ctx.lineTo(330, 300);
  ctx.lineTo(520, 170);
  ctx.lineTo(730, 310);
  ctx.lineTo(900, 190);
  ctx.lineTo(WIDTH, 290);
  ctx.lineTo(WIDTH, HEIGHT);
  ctx.lineTo(0, HEIGHT);
  ctx.fill();

  // 땅
  ctx.fillStyle = field.ground;
  ctx.fillRect(0, 300, WIDTH, HEIGHT - 300);

  const selected = document.getElementById("field").value;

  if (selected === "desert") drawDesert();
  if (selected === "jungle") drawJungle();
  if (selected === "snow") drawSnow();
  if (selected === "grassland") drawGrassland();

  ctx.fillStyle = "rgba(0,0,0,0.35)";
  ctx.fillRect(15, 15, 160, 35);

  ctx.fillStyle = "white";
  ctx.font = "bold 18px Arial";
  ctx.fillText(field.name, 28, 39);
}

function drawTree(x, y, scale, snowy = false) {
  ctx.fillStyle = "#65452c";
  ctx.fillRect(
    x - 7 * scale,
    y - 65 * scale,
    14 * scale,
    70 * scale
  );

  ctx.fillStyle = snowy ? "#f4fbff" : "#27623a";
  ctx.beginPath();
  ctx.arc(x, y - 75 * scale, 38 * scale, 0, Math.PI * 2);
  ctx.fill();
}

function drawGrassland() {
  ctx.fillStyle = "#3c7836";

  for (let i = 0; i < 50; i++) {
    const x = (i * 137) % WIDTH;
    const y = 315 + (i * 47) % 210;
    ctx.fillRect(x, y, 3, 9);
  }

  drawTree(120, 290, 0.8);
  drawTree(750, 300, 0.7);
}

function drawDesert() {
  ctx.fillStyle = "#b9874c";

  for (let i = 0; i < 8; i++) {
    const x = i * 145 + 30;

    ctx.beginPath();
    ctx.ellipse(
      x, 390 + (i % 2) * 45,
      60, 13, 0, 0, Math.PI * 2
    );
    ctx.fill();
  }

  drawCactus(150, 300);
  drawCactus(760, 315);
}

function drawCactus(x, y) {
  ctx.fillStyle = "#347b43";
  ctx.fillRect(x, y - 65, 15, 75);
  ctx.fillRect(x - 18, y - 40, 20, 10);
  ctx.fillRect(x - 18, y - 40, 10, 25);
  ctx.fillRect(x + 12, y - 55, 20, 10);
  ctx.fillRect(x + 22, y - 55, 10, 25);
}

function drawJungle() {
  drawTree(80, 310, 1.4);
  drawTree(230, 300, 1.1);
  drawTree(710, 300, 1.3);
  drawTree(880, 305, 1.2);

  ctx.fillStyle = "#205b38";

  for (let i = 0; i < 20; i++) {
    ctx.beginPath();
    ctx.ellipse(
      i * 53,
      360 + (i % 3) * 35,
      30, 9, 0.3, 0, Math.PI * 2
    );
    ctx.fill();
  }
}

function drawSnow() {
  ctx.fillStyle = "rgba(255,255,255,0.8)";

  for (let i = 0; i < 65; i++) {
    const x = (i * 113) % WIDTH;
    const y = (i * 61) % HEIGHT;

    ctx.beginPath();
    ctx.arc(x, y, 2, 0, Math.PI * 2);
    ctx.fill();
  }

  drawTree(150, 300, 0.9, true);
  drawTree(780, 300, 0.8, true);
}

// 공룡 생성
function chooseDinosaur() {
  const wantCarnivore =
    Math.random() < settings().carnivoreChance;

  const choices = dinosaurTypes.filter(dino =>
    wantCarnivore
      ? dino.type === "carnivore"
      : dino.type === "herbivore"
  );

  return choices[
    Math.floor(Math.random() * choices.length)
  ];
}

function spawnDinosaur() {
  const template = chooseDinosaur();
  const direction = Math.random() < 0.5 ? 1 : -1;

  dinosaurs.push({
    ...template,
    x: direction === 1 ? -60 : WIDTH + 60,
    y: 330 + Math.random() * 155,
    direction,
    speed: template.speed * settings().speed,
    wobble: Math.random() * Math.PI * 2,
    scale: 0.75 + Math.random() * 0.35
  });
}

// 탐험가 NPC
function spawnExplorer() {
  explorers.push({
    x: Math.random() * (WIDTH - 100) + 50,
    y: 470,
    phase: Math.random() * 6
  });
}

function drawDinosaurs(delta) {
  dinosaurs.forEach(dino => {
    dino.wobble += delta * 5;

    const bob = Math.sin(dino.wobble) * 3;

    ctx.save();
    ctx.translate(dino.x, dino.y + bob);

    if (dino.direction < 0) {
      ctx.scale(-1, 1);
    }

    ctx.font = (dino.size * dino.scale) + "px Arial";
    ctx.textAlign = "center";
    ctx.textBaseline = "middle";
    ctx.fillText(dino.emoji, 0, 0);

    ctx.restore();

    // 이름 표시
    ctx.fillStyle = "rgba(0,0,0,0.55)";
    ctx.fillRect(dino.x - 65, dino.y - 48, 130, 20);

    ctx.fillStyle = "white";
    ctx.font = "12px Arial";
    ctx.textAlign = "center";
    ctx.fillText(dino.name, dino.x, dino.y - 34);
  });
}

function drawExplorers(delta) {
  explorers.forEach(person => {
    person.phase += delta * 2;

    const bob = Math.sin(person.phase) * 2;

    ctx.font = "30px Arial";
    ctx.textAlign = "center";
    ctx.fillText("🧑‍🚀", person.x, person.y + bob);

    ctx.fillStyle = "white";
    ctx.font = "12px Arial";
    ctx.fillText("탐험가", person.x, person.y + 18);
  });
}

// 명중 효과
function createParticles(x, y, color = "#b5ed71") {
  for (let i = 0; i < 9; i++) {
    particles.push({
      x,
      y,
      vx: (Math.random() - 0.5) * 180,
      vy: (Math.random() - 0.5) * 180,
      life: 1,
      size: 2 + Math.random() * 4,
      color
    });
  }
}

function updateParticles(delta) {
  particles.forEach(p => {
    p.x += p.vx * delta;
    p.y += p.vy * delta;
    p.life -= delta * 2;
  });

  particles = particles.filter(p => p.life > 0);
}

function drawParticles() {
  particles.forEach(p => {
    ctx.globalAlpha = p.life;
    ctx.fillStyle = p.color;

    ctx.beginPath();
    ctx.arc(p.x, p.y, p.size, 0, Math.PI * 2);
    ctx.fill();

    ctx.globalAlpha = 1;
  });
}

// 공룡 이동
function updateDinosaurs(delta) {
  dinosaurs.forEach(dino => {
    dino.x += dino.speed * dino.direction * delta;

    if (dino.x > WIDTH + 80) {
      dino.direction = -1;
    }

    if (dino.x < -80) {
      dino.direction = 1;
    }

    dino.y += Math.sin(dino.wobble) * 8 * delta;
    dino.y = Math.max(330, Math.min(490, dino.y));
  });
}

function updateExplorers(delta) {
  explorers.forEach(person => {
    person.x += Math.sin(person.phase) * 10 * delta;
  });
}

// 조준점
function drawCrosshair() {
  ctx.save();

  ctx.strokeStyle = "white";
  ctx.lineWidth = 2;

  ctx.beginPath();
  ctx.arc(mouse.x, mouse.y, 12, 0, Math.PI * 2);

  ctx.moveTo(mouse.x - 20, mouse.y);
  ctx.lineTo(mouse.x - 7, mouse.y);

  ctx.moveTo(mouse.x + 7, mouse.y);
  ctx.lineTo(mouse.x + 20, mouse.y);

  ctx.moveTo(mouse.x, mouse.y - 20);
  ctx.lineTo(mouse.x, mouse.y - 7);

  ctx.moveTo(mouse.x, mouse.y + 7);
  ctx.lineTo(mouse.x, mouse.y + 20);

  ctx.stroke();
  ctx.restore();
}

// 발사
function shoot() {
  if (!playing || reloading) return;

  const now = Date.now();

  if (now - lastShot < 250) return;

  if (ammo <= 0) {
    message.textContent =
      "탄약이 없어요! R키를 눌러 재장전하세요.";
    return;
  }

  lastShot = now;
  ammo--;

  let targetIndex = -1;
  let closestDistance = Infinity;

  dinosaurs.forEach((dino, index) => {
    const dx = mouse.x - dino.x;
    const dy = mouse.y - dino.y;

    const distance = Math.sqrt(dx * dx + dy * dy);
    const radius = dino.size * dino.scale * 0.65;

    if (distance < radius && distance < closestDistance) {
      closestDistance = distance;
      targetIndex = index;
    }
  });

  if (targetIndex !== -1) {
    const target = dinosaurs[targetIndex];

    score += target.points;
    hits++;

    createParticles(target.x, target.y);

    message.textContent =
      target.name + " 명중! +" + target.points + "점";

    dinosaurs.splice(targetIndex, 1);
  } else {
    message.textContent = "빗나갔어요!";
    createParticles(mouse.x, mouse.y, "#ffffff");
  }

  updateStatus();

  if (ammo === 0) {
    message.textContent =
      "탄약이 떨어졌어요! R키로 재장전하세요.";
  }
}

// 재장전
function reload() {
  if (!playing || reloading || ammo === maxAmmo) return;

  reloading = true;
  reloadMessage.textContent = "재장전 중...";
  message.textContent = "에너지탄을 충전하고 있어요.";

  setTimeout(() => {
    ammo = maxAmmo;
    reloading = false;
    reloadMessage.textContent = "";
    message.textContent = "재장전 완료!";
    updateStatus();
  }, 1400);
}

// 게임 업데이트
function update(delta) {
  if (!playing) return;

  spawnTimer += delta;

  if (spawnTimer >= settings().spawn) {
    spawnDinosaur();
    spawnTimer = 0;
  }

  updateDinosaurs(delta);
  updateExplorers(delta);
  updateParticles(delta);
}

// 화면 그리기
function draw(delta) {
  drawBackground();
  drawExplorers(delta);
  drawDinosaurs(delta);
  drawParticles();

  if (playing) {
    drawCrosshair();
  }
}

// 게임 반복 실행
function gameLoop(timestamp) {
  const delta = Math.min((timestamp - lastTime) / 1000, 0.05);
  lastTime = timestamp;

  update(delta);
  draw(delta);

  requestAnimationFrame(gameLoop);
}

// 게임 시작
function startGame() {
  score = 0;
  hits = 0;
  ammo = maxAmmo;

  dinosaurs = [];
  explorers = [];
  particles = [];

  spawnTimer = 0;
  playing = true;
  reloading = false;

  reloadMessage.textContent = "";
  message.textContent = "공룡을 조준하고 클릭하세요!";

  spawnExplorer();
  updateStatus();

  document.getElementById("start").textContent =
    "게임 다시 시작";
}

// 마우스 조준
canvas.addEventListener("mousemove", event => {
  const rect = canvas.getBoundingClientRect();

  mouse.x = (event.clientX - rect.left) *
    (WIDTH / rect.width);

  mouse.y = (event.clientY - rect.top) *
    (HEIGHT / rect.height);
});

// 클릭 발사
canvas.addEventListener("click", shoot);

// R키 재장전
document.addEventListener("keydown", event => {
  if (event.key.toLowerCase() === "r") {
    reload();
  }
});

// 시작 버튼
document.getElementById("start")
  .addEventListener("click", startGame);

// 첫 화면
draw(0);
updateStatus();
requestAnimationFrame(gameLoop);

</script>
</body>
</html>
