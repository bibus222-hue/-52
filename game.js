// Классы оружия
const weapons = {
    hand: { name: 'Рука', minDamage: 1, maxDamage: 5, crit: true },
    sword: { name: 'Меч', minDamage: 7, maxDamage: 18, crit: true }
};

// Класс игрока
class Player {
    constructor(name) {
        this.name = name;
        this.questProgress = 0;
        this.weapon = weapons.hand;
        this.saves = [];
    }
}

// Инициализация игроков
let player1 = new Player('Player_1');
let player2 = new Player('Player_2');
let currentPlayer = player1;

// Функция для логирования в консоль
function log(message) {
    const console = document.getElementById('console');
    console.innerHTML += '> ' + message + '<br>';
    console.scrollTop = console.scrollHeight;
}

// 1. Случайный урон
function getRandomDamage(weapon) {
    let damage = Math.floor(Math.random() * (weapon.maxDamage - weapon.minDamage + 1)) + weapon.minDamage;
    
    // 20% шанс крита
    if (weapon.crit && Math.random() < 0.2) {
        damage *= 2;
        log('💥 КРИТИЧЕСКИЙ УДАР! x2');
    }
    
    return damage;
}

function attack() {
    const damage = getRandomDamage(currentPlayer.weapon);
    log(`${currentPlayer.name} нанес ${damage} урона (${currentPlayer.weapon.name})`);
    updateUI();
}

// Смена оружия
function equipSword() {
    currentPlayer.weapon = weapons.sword;
    log(`⚔️ ${currentPlayer.name} экипировал Меч`);
    
    // 2. Прогресс квеста для конкретного игрока
    if (currentPlayer.questProgress === 0) {
        currentPlayer.questProgress = 1;
        log(`🎯 Квест step0 выполнен! Прогресс: 1/3`);
    }
    
    updateUI();
}

function equipHand() {
    currentPlayer.weapon = weapons.hand;
    log(`✊ ${currentPlayer.name} экипировал Руку`);
    updateUI();
}

// 2. Переключение игроков
function switchPlayer() {
    currentPlayer = currentPlayer === player1 ? player2 : player1;
    log(`🔄 Текущий игрок: ${currentPlayer.name} (Прогресс: ${currentPlayer.questProgress}/3)`);
    updateUI();
    
    // Скрываем список сохранений при смене игрока
    document.getElementById('savesContainer').style.display = 'none';
}

// 3. Система сохранений (используем localStorage)
function saveGame() {
    const saveName = prompt('Введите название сохранения:', `save_${Date.now()}`);
    if (!saveName) return;
    
    const saveData = {
        name: saveName,
        date: new Date().toLocaleString(),
        questProgress: currentPlayer.questProgress,
        weapon: currentPlayer.weapon.name,
        health: 100 // для примера
    };
    
    // Сохраняем в localStorage с привязкой к игроку
    const key = `saves_${currentPlayer.name}`;
    const saves = JSON.parse(localStorage.getItem(key) || '[]');
    saves.push(saveData);
    localStorage.setItem(key, JSON.stringify(saves));
    
    log(`💾 Игра сохранена как "${saveName}" для ${currentPlayer.name}`);
}

function loadSavesList() {
    const key = `saves_${currentPlayer.name}`;
    const saves = JSON.parse(localStorage.getItem(key) || '[]');
    const savesContainer = document.getElementById('savesContainer');
    const savesList = document.getElementById('savesList');
    
    savesList.innerHTML = '';
    
    if (saves.length === 0) {
        savesList.innerHTML = '<p>Нет сохранений</p>';
    } else {
        saves.forEach((save, index) => {
            const saveItem = document.createElement('div');
            saveItem.className = 'save-item';
            saveItem.innerHTML = `
                <span>💾 ${save.name}</span>
                <span>${save.date} | Квест: ${save.questProgress}/3</span>
                <button onclick="loadSave(${index})" style="background: #44aa44;">Загрузить</button>
            `;
            savesList.appendChild(saveItem);
        });
    }
    
    savesContainer.style.display = 'block';
    log(`📁 Загружено ${saves.length} сохранений для ${currentPlayer.name}`);
}

function loadSave(index) {
    const key = `saves_${currentPlayer.name}`;
    const saves = JSON.parse(localStorage.getItem(key) || '[]');
    
    if (saves[index]) {
        const save = saves[index];
        currentPlayer.questProgress = save.questProgress;
        currentPlayer.weapon = save.weapon === 'Меч' ? weapons.sword : weapons.hand;
        
        log(`📂 Загружено сохранение "${save.name}"`);
        log(`   Прогресс: ${save.questProgress}/3, Оружие: ${save.weapon}`);
        updateUI();
    }
}

// Обновление интерфейса
function updateUI() {
    document.getElementById('currentPlayerName').textContent = currentPlayer.name;
    document.getElementById('questProgress').textContent = currentPlayer.questProgress;
    document.getElementById('weaponName').textContent = currentPlayer.weapon.name;
    document.getElementById('weaponDamage').textContent = 
        `${currentPlayer.weapon.minDamage}-${currentPlayer.weapon.maxDamage}`;
}

// Инициализация
log('🎮 RPG Quest System запущена!');
updateUI();