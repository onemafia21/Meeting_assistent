let eventsData = [];

function loadEvents() {
    fetch("../my_calendar/events.json?ts=" + Date.now())
        .then(res => res.json())
        .then(data => {
            eventsData = data;
            renderCalendar();
        });
}
function deleteTask(index) {
    eventsData.splice(index, 1);

    fetch("/delete", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify(eventsData)
    }).then(() => loadEvents());
}


function renderCalendar() {
    const calendar = document.getElementById("calendar");
    calendar.innerHTML = "";
    calendar.className = "calendar";

    const today = new Date();
    const year = today.getFullYear();
    const month = today.getMonth();

    const firstDay = new Date(year, month, 1).getDay();
    const daysInMonth = new Date(year, month + 1, 0).getDate();

    // Empty cells before month starts
    for (let i = 0; i < firstDay; i++) {
        calendar.appendChild(document.createElement("div"));
    }

    for (let day = 1; day <= daysInMonth; day++) {
        const dayDiv = document.createElement("div");
        dayDiv.className = "day";

        const dateStr = `${year}-${String(month+1).padStart(2,"0")}-${String(day).padStart(2,"0")}`;

        dayDiv.innerHTML = `<div class="date">${day}</div>`;

        eventsData
            .filter(e => e.date.startsWith(dateStr))
            .forEach((task, index) => {
                const taskDiv = document.createElement("div");
                taskDiv.className = `task ${task.priority.toLowerCase()}`;
                taskDiv.innerHTML = `
                    ${task.title} <br>
                    👤 ${task.assigned_to} ⏰ ${task.time}
                    <span class="delete" onclick="deleteTask(${index})">✖</span>
                `;
                dayDiv.appendChild(taskDiv);
            });

        calendar.appendChild(dayDiv);
    }
}

loadEvents();
setInterval(loadEvents, 3000);
