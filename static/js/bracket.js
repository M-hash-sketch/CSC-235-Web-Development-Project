
// Store tournament winners
let winners = {};

// Define where each winner advances
const advancement = {
    1: { nextMatch: 5, slot: 0 },
    2: { nextMatch: 5, slot: 1 },
    3: { nextMatch: 6, slot: 0 },
    4: { nextMatch: 6, slot: 1 },
    5: { nextMatch: 7, slot: 0 },
    6: { nextMatch: 7, slot: 1 }
};

// Get the two team buttons for a match
function getMatchButtons(matchNumber) {
    return document.querySelectorAll(
        `button.team-btn[data-match="${matchNumber}"]`
    );
}

// Get placeholder text for a match
function getPlaceholder(matchNumber, slot) {
    if (matchNumber === 5) {
        return `Winner of Match ${slot + 1}`;
    }

    if (matchNumber === 6) {
        return `Winner of Match ${slot + 3}`;
    }

    return `Winner of Match ${slot + 5}`;
}

// Listen for team button clicks
document.addEventListener("click", function(event) {

    if (!event.target.classList.contains("team-btn")) {
        return;
    }

    if (event.target.disabled) {
        return;
    }

    const matchNumber = Number(event.target.dataset.match);
    const selectedTeam = event.target.dataset.team;

    selectWinner(matchNumber, selectedTeam);
});

// Select a winner
function selectWinner(matchNumber, selectedTeam) {

    // Clear only later-round selections
    clearDownstream(matchNumber);

    // Store the winner
    winners[matchNumber] = selectedTeam;

    // Highlight the selected team in this match
    const buttons = getMatchButtons(matchNumber);

    buttons.forEach(button => {
        button.classList.toggle(
            "active",
            button.dataset.team === selectedTeam
        );
    });

    // Advance winner to next round
    const next = advancement[matchNumber];

    if (next) {
        const nextButtons = getMatchButtons(next.nextMatch);
        const targetButton = nextButtons[next.slot];

        if (!targetButton) {
            console.error("Next match button not found.");
            return;
        }

        targetButton.textContent = selectedTeam;
        targetButton.dataset.team = selectedTeam;
        targetButton.disabled = false;
    }

    // Update champion display
    const championDisplay =
        document.getElementById("tournament-winner");

    if (championDisplay) {
        championDisplay.textContent =
            winners[7] || "No Champion Selected";
    }
}

// Clear later rounds only

function clearDownstream(matchNumber) {

    const next = advancement[matchNumber];

    if (!next) {
        return;
    }

    // Remove the winner of the next match
    delete winners[next.nextMatch];

    // Remove the previous selection highlight
    const nextButtons = getMatchButtons(next.nextMatch);

    nextButtons.forEach(button => {
        button.classList.remove("active");
    });

    // Clear only the position affected by this match
    const targetButton = nextButtons[next.slot];

    if (targetButton) {
        targetButton.textContent =
            getPlaceholder(next.nextMatch, next.slot);

        targetButton.dataset.team = "";
        targetButton.disabled = true;
    }

    // Clear the corresponding position in the following round
    clearDownstream(next.nextMatch);

    // Reset champion display
    const championDisplay =
        document.getElementById("tournament-winner");

    if (championDisplay) {
        championDisplay.textContent = "No Champion Selected";
    }
}

// Save tournament predictions
const saveButton = document.getElementById("save-predictions");

if (saveButton) {
    saveButton.addEventListener("click", function() {

        if (Object.keys(winners).length !== 7) {
            alert("Please select a winner for all seven matches first.");
            return;
        }

        fetch("/save-predictions", {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify({
                winners: winners
            })
        })

        .then(response => response.json().then(data => ({
            status: response.status,
            data: data
        })))

        .then(result => {

            if (result.status === 401) {
                alert("Please log in before saving your predictions.");
                window.location.href = "/login";
            }

            else if (result.status === 200) {
                alert(result.data.message);
            }

            else {
                alert("There was a problem saving your predictions.");
            }

        })

        .catch(error => {
            console.error("Error:", error);
            alert("Could not connect to the server.");
        });

    });
}
