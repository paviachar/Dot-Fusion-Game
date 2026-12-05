
// --------------------------------------
// DOT FUSION - GAME CONFIGURATION
// --------------------------------------

const ROWS = 8;
const COLS = 6;

const COLORS = [
    "#e53935",
    "#1e88e5",
    "#43a047",
    "#fdd835",
    "#8e24aa",
    "#fb8c00"
];

const NAMES = [
    "Red",
    "Blue",
    "Green",
    "Yellow",
    "Purple",
    "Orange"
];

// --------------------------------------
// GAME VARIABLES
// --------------------------------------

let players = 2;
let currentPlayer = 0;

let cells = [];
let played = [];

let busy = false;
let gameOver = false;

// --------------------------------------
// HTML ELEMENTS
// --------------------------------------

const setupScreen = document.getElementById("setupScreen");
const gameScreen = document.getElementById("gameScreen");

const gameBoard = document.getElementById("gameBoard");

const turnText = document.getElementById("turnText");
const turnDot = document.getElementById("turnDot");

const playerStatus = document.getElementById("playerStatus");

const winnerMessage = document.getElementById("winnerMessage");

// --------------------------------------
// PLAYER SELECTION
// --------------------------------------

document.querySelectorAll(".player-btn").forEach(button => {

    button.addEventListener("click", function () {

        document.querySelectorAll(".player-btn").forEach(btn => {
            btn.classList.remove("active");
        });

        this.classList.add("active");

        players = Number(this.dataset.players);

    });

});

// --------------------------------------
// BUTTON EVENTS
// --------------------------------------

document.getElementById("startBtn").addEventListener("click", startGame);

document.getElementById("restartBtn").addEventListener("click", startGame);

document.getElementById("changeBtn").addEventListener("click", () => {

    gameScreen.classList.add("hidden");

    setupScreen.classList.remove("hidden");

});

// --------------------------------------
// START GAME
// --------------------------------------

function startGame() {

    cells = Array.from(
        { length: ROWS * COLS },
        () => ({
            count: 0,
            owner: -1
        })
    );

    currentPlayer = 0;

    played = Array(players).fill(false);

    busy = false;
    gameOver = false;

    winnerMessage.classList.add("hidden");

    setupScreen.classList.add("hidden");

    gameScreen.classList.remove("hidden");

    createBoard();

    render();

}

// --------------------------------------
// CREATE BOARD
// --------------------------------------

function createBoard() {

    gameBoard.innerHTML = "";

    for (let i = 0; i < ROWS * COLS; i++) {

        const cell = document.createElement("div");

        cell.className = "cell";

        cell.addEventListener("click", () => {
            handleClick(i);
        });

        gameBoard.appendChild(cell);

    }

}

// --------------------------------------
// FIND CRITICAL MASS
// --------------------------------------

function criticalMass(index) {

    const x = index % COLS;

    const y = Math.floor(index / COLS);

    let neighbors = 4;

    if (x === 0 || x === COLS - 1) {
        neighbors--;
    }

    if (y === 0 || y === ROWS - 1) {
        neighbors--;
    }

    return neighbors;

}

// --------------------------------------
// FIND NEIGHBORING CELLS
// --------------------------------------

function getNeighbors(index) {

    const x = index % COLS;

    const y = Math.floor(index / COLS);

    const neighbors = [];

    if (x > 0) {
        neighbors.push(index - 1);
    }

    if (x < COLS - 1) {
        neighbors.push(index + 1);
    }

    if (y > 0) {
        neighbors.push(index - COLS);
    }

    if (y < ROWS - 1) {
        neighbors.push(index + COLS);
    }

    return neighbors;

}

// --------------------------------------
// COUNT PLAYER DOTS
// --------------------------------------

function countPlayerDots(player) {

    return cells.filter(cell => {
        return cell.owner === player;
    }).length;

}

// --------------------------------------
// CHECK PLAYER ELIMINATION
// --------------------------------------

function isPlayerOut(player) {

    return played[player] && countPlayerDots(player) === 0;

}

// --------------------------------------
// FIND WINNER
// --------------------------------------

function findWinner() {

    const alivePlayers = [];

    for (let p = 0; p < players; p++) {

        if (!isPlayerOut(p)) {
            alivePlayers.push(p);
        }

    }

    if (alivePlayers.length === 1) {
        return alivePlayers[0];
    }

    return -1;

}

// --------------------------------------
// HANDLE CELL CLICK
// --------------------------------------

function handleClick(index) {

    if (busy || gameOver) {
        return;
    }

    const cell = cells[index];

    // Only empty cells or current player's cells are allowed
    if (cell.owner !== -1 && cell.owner !== currentPlayer) {
        return;
    }

    busy = true;

    cell.owner = currentPlayer;

    cell.count++;

    played[currentPlayer] = true;

    render();

    setTimeout(resolveBursts, 150);

}

// --------------------------------------
// RESOLVE BURST AND CHAIN REACTIONS
// --------------------------------------

function resolveBursts() {

    if (gameOver) {
        return;
    }

    const burstCells = [];

    // Find all cells ready to burst
    cells.forEach((cell, index) => {

        if (cell.count >= criticalMass(index)) {
            burstCells.push(index);
        }

    });

    // If no burst is possible, finish the turn
    if (burstCells.length === 0) {

        endTurn();

        return;

    }

    // Process all bursting cells
    burstCells.forEach(index => {

        const cell = cells[index];

        const mass = criticalMass(index);

        // Remove dots from bursting cell
        cell.count -= mass;

        // Clear ownership if no dots remain
        if (cell.count === 0) {
            cell.owner = -1;
        }

        // Send one dot to each neighbor
        getNeighbors(index).forEach(neighborIndex => {

            const neighbor = cells[neighborIndex];

            neighbor.count++;

            // Neighbor changes to current player's color
            neighbor.owner = currentPlayer;

        });

    });

    render();

    // Check whether only one player remains
    const winner = findWinner();

    if (winner !== -1) {

        finishGame(winner);

        return;

    }

    // Continue chain reaction
    setTimeout(resolveBursts, 260);

}

// --------------------------------------
// END TURN
// --------------------------------------

function endTurn() {

    const winner = findWinner();

    if (winner !== -1) {

        finishGame(winner);

        return;

    }

    // Move to next active player
    let attempts = 0;

    do {

        currentPlayer = (currentPlayer + 1) % players;

        attempts++;

    } while (
        isPlayerOut(currentPlayer) &&
        attempts < players
    );

    busy = false;

    render();

}

// --------------------------------------
// FINISH GAME
// --------------------------------------

function finishGame(winner) {

    gameOver = true;

    busy = false;

    currentPlayer = winner;

    render();

    winnerMessage.textContent =
        "🏆 " + NAMES[winner] + " Wins!";

    winnerMessage.style.color = COLORS[winner];

    winnerMessage.classList.remove("hidden");

    turnText.textContent = NAMES[winner] + " Wins!";

    turnDot.style.backgroundColor = COLORS[winner];

}

// --------------------------------------
// DISPLAY GAME BOARD
// --------------------------------------

function render() {

    const boardCells = gameBoard.children;

    cells.forEach((cell, index) => {

        const element = boardCells[index];

        element.innerHTML = "";

        element.classList.remove("invalid");

        // Display dots
        if (cell.owner !== -1) {

            const dotCount = Math.min(cell.count, 4);

            for (let i = 0; i < dotCount; i++) {

                const dot = document.createElement("div");

                dot.className = "dot";

                dot.style.backgroundColor = COLORS[cell.owner];

                element.appendChild(dot);

            }

        }

        // Mark cells belonging to other players
        if (
            cell.owner !== -1 &&
            cell.owner !== currentPlayer
        ) {

            element.classList.add("invalid");

        }

    });

    updatePlayerStatus();

    // Display current player's turn
    turnText.textContent = NAMES[currentPlayer] + "'s Turn";

    turnDot.style.backgroundColor = COLORS[currentPlayer];

}

// --------------------------------------
// UPDATE PLAYER STATUS
// --------------------------------------

function updatePlayerStatus() {

    playerStatus.innerHTML = "";

    for (let p = 0; p < players; p++) {

        const badge = document.createElement("div");

        badge.className = "player-badge";

        const eliminated = isPlayerOut(p);

        if (eliminated) {
            badge.classList.add("out");
        }

        badge.style.backgroundColor = COLORS[p];

        badge.textContent =
            NAMES[p] +
            (eliminated
                ? " (Out)"
                : " (" + countPlayerDots(p) + ")"
            );

        playerStatus.appendChild(badge);

    }

}
