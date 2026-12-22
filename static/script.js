// Add and remove destination cards without refreshing the page.
const propertyList = document.getElementById("propertyList");
const addPropertyButton = document.getElementById("addProperty");
const limitNote = document.getElementById("limitNote");

// The limit comes from app.py (MAX_PROPERTIES) so both sides always agree.
const maxProperties = parseInt(propertyList.dataset.max, 10) || 8;

// Update the destination labels after a card is added or removed.
function updatePropertyNumbers() {
    const propertyCards = propertyList.querySelectorAll(".property-item");

    propertyCards.forEach((card, index) => {
        const numberLabel = card.querySelector(".property-number");
        const removeButton = card.querySelector(".remove-button");

        numberLabel.textContent = `Destination ${index + 1}`;

        // Keep at least one destination in the form.
        removeButton.disabled = propertyCards.length === 1;
    });

    // Stop adding cards once the maximum is reached.
    const limitReached = propertyCards.length >= maxProperties;
    addPropertyButton.disabled = limitReached;
    limitNote.hidden = !limitReached;
}

// Create another destination form using the same input names.
addPropertyButton.addEventListener("click", function () {
    if (propertyList.querySelectorAll(".property-item").length >= maxProperties) {
        return;
    }

    const newCard = document.createElement("div");
    newCard.className = "property-item";

    newCard.innerHTML = `
        <div class="property-topline">
            <span class="property-number"></span>
            <button type="button" class="remove-button">Remove</button>
        </div>

        <div class="form-grid">
            <div class="form-group">
                <label>Property / place name</label>
                <input type="text" name="property_name[]" placeholder="e.g. Tamarind Square" required>
            </div>

            <div class="form-group">
                <label>Viewing duration</label>
                <select name="viewing_duration[]" required>
                    <option value="">Select duration</option>
                    <option value="15">15 minutes</option>
                    <option value="30">30 minutes</option>
                    <option value="45">45 minutes</option>
                    <option value="60">1 hour</option>
                    <option value="90">1 hour 30 minutes</option>
                    <option value="120">2 hours</option>
                </select>
            </div>

            <div class="form-group full-width">
                <label>Full address</label>
                <input type="text" name="property_address[]" placeholder="Enter the destination address" required>
            </div>
        </div>
    `;

    propertyList.appendChild(newCard);
    updatePropertyNumbers();
});

// Event delegation means the remove buttons also work on newly added cards.
propertyList.addEventListener("click", function (event) {
    if (event.target.classList.contains("remove-button")) {
        const propertyCards = propertyList.querySelectorAll(".property-item");

        // Do not allow the user to remove the final remaining destination.
        if (propertyCards.length > 1) {
            event.target.closest(".property-item").remove();
            updatePropertyNumbers();
        }
    }
});

// Small-screen navigation menu.
const menuToggle = document.getElementById("menuToggle");
const navbar = document.querySelector(".navbar");

menuToggle.addEventListener("click", function () {
    navbar.classList.toggle("menu-open");
});

// Set today's date as the earliest date that can be selected.
const tourDateInput = document.getElementById("tour_date");
const today = new Date();
const localToday = new Date(today.getTime() - today.getTimezoneOffset() * 60000)
    .toISOString()
    .split("T")[0];

tourDateInput.min = localToday;

// Clear Form button: empty every field and keep only one destination card.
const clearFormButton = document.getElementById("clearForm");

clearFormButton.addEventListener("click", function () {
    const form = document.querySelector(".planner-form");

    form.querySelectorAll('input[type="text"], input[type="date"]').forEach(function (input) {
        input.value = "";
    });
    form.querySelectorAll("select").forEach(function (select) {
        select.value = "";
    });
    document.getElementById("tour_start_time").value = "09:00";

    // Remove every destination card except the first one.
    propertyList.querySelectorAll(".property-item").forEach(function (card, index) {
        if (index > 0) {
            card.remove();
        }
    });

    // Remove the red error box if it is showing.
    const errorBox = form.querySelector(".form-errors");
    if (errorBox) {
        errorBox.remove();
    }

    updatePropertyNumbers();
    document.getElementById("plan-tour").scrollIntoView();
});

// Run once when the page loads so the first Remove button is disabled.
updatePropertyNumbers();