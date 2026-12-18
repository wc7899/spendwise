
const API_URL = "http://127.0.0.1:8000";

let categoryChart = null;
let storeChart = null;
let monthlyChart = null;

// Load all dashboard information
async function loadDashboard() {
    try {
        const startDate = document.getElementById("start-date").value;
        const endDate = document.getElementById("end-date").value;

        const params = new URLSearchParams();

        if (startDate) {
            params.append("start_date", startDate);
        }

        if (endDate) {
            params.append("end_date", endDate);
        }

        const queryString = params.toString()

        const [tripsResponse, categoryResponse, storeResponse, monthlyResponse] =
            await Promise.all([
                fetch(`${API_URL}/trips${queryString ? "?" + queryString : ""}`),

                fetch(`${API_URL}/analytics/category${queryString ? "?" + queryString : ""}`),

                fetch(`${API_URL}/analytics/store${queryString ? "?" + queryString : ""}`),

                fetch(`${API_URL}/analytics/monthly${queryString ? "?" + queryString : ""}`)
            ]);

        if (!tripsResponse.ok || !categoryResponse.ok ||
            !storeResponse.ok || !monthlyResponse.ok) {
            throw new Error("Failed to load dashboard data");
        }

        const trips = await tripsResponse.json();
        const categories = await categoryResponse.json();
        const stores = await storeResponse.json();
        const monthly = await monthlyResponse.json();

        displaySummary(trips);
        displayCategories(categories);
        displayStores(stores);
        displayMonthly(monthly);
        displayTrips(trips);

    } catch (error) {
        console.error("Dashboard error:", error);
    }
}

// Display summary cards
function displaySummary(trips) {
    const totalSpending = trips.reduce(
        (sum, trip) => sum + trip.total, 0
    );

    document.getElementById("total-spending").textContent =
        `$${totalSpending.toFixed(2)}`;

    document.getElementById("total-trips").textContent =
        trips.length;
}

// Display category spending
function displayCategories(categories) {
    const container = document.getElementById("category-results");

    container.innerHTML = categories.map(item =>
        `<p>${item.category}: $${item.total.toFixed(2)}</p>`
    ).join("");

    const labels = categories.map(item => item.category);
    const values = categories.map(item => item.total);

    const ctx = document.getElementById("category-chart");

    if (categoryChart) {
        categoryChart.destroy();
    }

    categoryChart = new Chart(ctx, {
        type: "pie",
        data: {
            labels: labels,
            datasets: [{
                label: "Spending by Category",
                data: values
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    position: "bottom"
                }
            }
        }
    });
}

// Display store spending
function displayStores(stores) {
    const container = document.getElementById("store-results");

    container.innerHTML = stores.map(item =>
        `<p>${item.store}: $${item.total.toFixed(2)}</p>`
    ).join("");

    const labels = stores.map(item => item.store);
    const values = stores.map(item => item.total);

    const ctx = document.getElementById("store-chart");

    if (storeChart) {
        storeChart.destroy();
    }

    storeChart = new Chart(ctx, {
        type: "bar",
        data: {
            labels: labels,
            datasets: [{
                label: "Total Spending ($)",
                data: values
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    display: false
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: "Amount ($)"
                    }
                }
            }
        }
    });
}

// Display monthly spending
function displayMonthly(monthly) {
    const container = document.getElementById("monthly-results");

    container.innerHTML = monthly.map(item =>
        `<p>${item.month}: $${item.total.toFixed(2)}</p>`
    ).join("");

    const labels = monthly.map(item => item.month);
    const values = monthly.map(item => item.total);

    const ctx = document.getElementById("monthly-chart");

    if (monthlyChart) {
        monthlyChart.destroy();
    }

    monthlyChart = new Chart(ctx, {
        type: "line",
        data: {
            labels: labels,
            datasets: [{
                label: "Monthly Spending ($)",
                data: values,
                tension: 0.3,
                fill: false
            }]
        },
        options: {
            responsive: true,
            scales: {
                y: {
                    beginAtZero: true,
                    title: {
                        display: true,
                        text: "Amount ($)"
                    }
                }
            }
        }
    });
}

// Display shopping trips
function displayTrips(trips) {
    const container = document.getElementById("trip-results");

    container.innerHTML = trips.map(trip =>
        `<div class="trip">
            <h3>${trip.store}</h3>
            <p>Date: ${trip.purchase_date}</p>
            <p>Total: $${trip.total.toFixed(2)}</p>
        </div>`
    ).join("");
}

// Load dashboard when page opens
loadDashboard();


// Add another purchase item to the form
document.getElementById("add-item-button").addEventListener("click", function () {

    const itemsContainer = document.getElementById("items-container");

    const newItem = document.createElement("div");
    newItem.classList.add("item-row");

    newItem.innerHTML = `
        <input
            type="text"
            class="item-name"
            placeholder="Item name"
            required
        >

        <input
            type="number"
            class="item-amount"
            placeholder="Amount"
            min="0"
            step="0.01"
            required
        >

        <select class="item-category" required>
            <option value="">Select category</option>
            <option value="Groceries">Groceries</option>
            <option value="Household">Household</option>
            <option value="Personal Care">Personal Care</option>
            <option value="Entertainment">Entertainment</option>
            <option value="Transportation">Transportation</option>
            <option value="Other">Other</option>
        </select>
    `;

    itemsContainer.appendChild(newItem);

});


// Submit a shopping trip
document.getElementById("trip-form").addEventListener("submit", async function (event) {
    event.preventDefault();

    const store = document.getElementById("store").value;
    const purchaseDate = document.getElementById("purchase-date").value;

    const itemRows = document.querySelectorAll(".item-row");

    const items = [];

    itemRows.forEach(row => {
        const itemName = row.querySelector(".item-name").value;
        const amount = parseFloat(row.querySelector(".item-amount").value);
        const category = row.querySelector(".item-category").value;

        items.push({
            item_name: itemName,
            amount: amount,
            category: category
        });
    });

    const shoppingTrip = {
        store: store,
        purchase_date: purchaseDate,
        items: items
    };

    try {
        const response = await fetch(`${API_URL}/trips`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json"
            },
            body: JSON.stringify(shoppingTrip)
        });

        const result = await response.json();

        if (!response.ok) {
            throw new Error(result.detail || "Failed to save shopping trip");
        }

        document.getElementById("form-message").textContent =
            "Shopping trip saved successfully!";

        document.getElementById("trip-form").reset();

        document.getElementById("items-container").innerHTML =
            document.querySelector(".item-row").outerHTML;

        loadDashboard();


    } catch (error) {
        document.getElementById("form-message").textContent =
            "Error: " + error.message;
    }
});

// Apply date filter
document.getElementById("filter-button").addEventListener("click", function () {
    const startDate = document.getElementById("start-date").value;
    const endDate = document.getElementById("end-date").value;

    if (startDate && endDate && startDate > endDate) {
        alert("Start date cannot be later than end date.");
        return;
    }

    loadDashboard();
});

// Reset date filter
document.getElementById("reset-button").addEventListener("click", function () {
    document.getElementById("start-date").value = "";
    document.getElementById("end-date").value = "";

    loadDashboard();
});
