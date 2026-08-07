// IoT Smart Parking System JavaScript

document.addEventListener('DOMContentLoaded', function() {
    // Sidebar toggle functionality
    const menuBtn = document.querySelector('.menu-btn');
    const closeBtn = document.querySelector('.close-btn');
    const sidebar = document.querySelector('.sidebar');
    const overlay = document.querySelector('.overlay');

    if (menuBtn) {
        menuBtn.addEventListener('click', function() {
            sidebar.classList.add('active');
            overlay.classList.add('active');
        });
    }

    if (closeBtn) {
        closeBtn.addEventListener('click', closeSidebar);
    }

    if (overlay) {
        overlay.addEventListener('click', closeSidebar);
    }

    function closeSidebar() {
        sidebar.classList.remove('active');
        overlay.classList.remove('active');
    }

    // Close sidebar when clicking nav items
    const navItems = document.querySelectorAll('.nav-item');
    navItems.forEach(item => {
        item.addEventListener('click', closeSidebar);
    });

    // CSRF token for Django POST requests
    function getCookie(name) {
        let cookieValue = null;
        if (document.cookie && document.cookie !== '') {
            const cookies = document.cookie.split(';');
            for (let i = 0; i < cookies.length; i++) {
                const cookie = cookies[i].trim();
                if (cookie.substring(0, name.length + 1) === (name + '=')) {
                    cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
                    break;
                }
            }
        }
        return cookieValue;
    }

    const csrftoken = getCookie('csrftoken');

    // Resolve alert functionality
    const resolveButtons = document.querySelectorAll('.resolve-btn');
    resolveButtons.forEach(btn => {
        btn.addEventListener('click', function() {
            const alertId = this.dataset.alertId;
            fetch('/api/resolve-alert/' + alertId + '/', {
                method: 'POST',
                headers: {
                    'X-CSRFToken': csrftoken,
                    'Content-Type': 'application/json',
                },
            })
            .then(response => response.json())
            .then(data => {
                if (data.success) {
                    location.reload();
                }
            })
            .catch(error => console.error('Error:', error));
        });
    });



    // Update parking slot visually
    function updateSlotUI(slotNumber, status) {

      const slotElement = document.getElementById(`slot-${slotNumber}`);
      const statusElement = document.getElementById(`slot-status-${slotNumber}`);

      if (!slotElement || !statusElement) return;

      // REMOVE OLD CLASSES
      slotElement.classList.remove('available', 'occupied');
      statusElement.classList.remove('available', 'occupied');

      // ADD NEW CLASSES
      slotElement.classList.add(status);
      statusElement.classList.add(status);

      // UPDATE TEXT
      statusElement.textContent =
        status.charAt(0).toUpperCase() + status.slice(1);
     }
});

let previousData = "";

function refreshDashboard() {

    fetch("/api/dashboard-data/")
        .then(response => response.json())
        .then(data => {

            const currentData = JSON.stringify(data);

            // Nothing changed -> do nothing
            if (currentData === previousData) {
                return;
            }

            previousData = currentData;

            // ==========================
            // COUNTERS
            // ==========================

            document.getElementById("available-count").textContent =
                data.available_count;

            document.getElementById("occupied-count").textContent =
                data.occupied_count;

            // ==========================
            // GATE STATUS
            // ==========================

            const gate =
                document.getElementById("gate-status");

            if (gate) {
                gate.textContent = 
                    data.gate_status.charAt(0).toUpperCase() +
                    data.gate_status.slice(1);
                gate.classList.remove("green", "red");
                if (data.gate_status === "open") {
                    gate.classList.add("green");
                } else {
                    gate.classList.add("red");
                }    
            }

            // ==========================
            // SLOT GRID
            // ==========================

            data.slots.forEach(slot => {

                const slotElement =
                    document.getElementById(`slot-${slot.slot_number}`);

                const statusElement =
                    document.getElementById(`slot-status-${slot.slot_number}`);

                if (!slotElement || !statusElement)
                    return;

                slotElement.classList.remove(
                    "available",
                    "occupied"
                );

                statusElement.classList.remove(
                    "available",
                    "occupied"
                );

                slotElement.classList.add(slot.status);
                statusElement.classList.add(slot.status);

                statusElement.textContent =
                    slot.status.charAt(0).toUpperCase() +
                    slot.status.slice(1);

            });

        })

        .catch(err => console.error(err));

}

// Refresh twice per second
setInterval(refreshDashboard, 10);