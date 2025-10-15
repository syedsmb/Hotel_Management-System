document.addEventListener("DOMContentLoaded", () => {
    fetchRooms();
});

function getCSRFToken() {
    return document.querySelector('meta[name="csrf-token"]').getAttribute('content');
}

function fetchRooms() {
    fetch("/api/rooms/")
        .then(response => {
            if (!response.ok) throw new Error("Network response was not ok");
            return response.json();
        })
        .then(data => {
            const roomsDiv = document.getElementById("rooms");
            roomsDiv.innerHTML = "";
            data.forEach(room => {
                const roomCard = document.createElement("div");
                roomCard.className = "room-card";
                roomCard.innerHTML = `
                    <img src="${room.image}" alt="Room Image" />
                    <h3>Room ${room.number}</h3>
                    <p>${room.type} — ₹${room.price}</p>
                    <p>${room.is_available ? "Available" : "Booked"}</p>
                    ${room.is_available ? `<button>Book Now</button>` : ""}
                `;
                roomsDiv.appendChild(roomCard);
            });
        })
        .catch(error => {
            console.error("Error fetching rooms:", error);
            document.getElementById("rooms").innerText = "Failed to load rooms.";
        });
}

function showBookingForm(roomId) {
    // clear all other forms
    document.querySelectorAll('[id^="form-"]').forEach(div => {
        div.innerHTML = "";
    });

    const formContainer = document.getElementById(`form-${roomId}`);
    formContainer.innerHTML = `
        <form onsubmit="submitBooking(event, ${roomId})">
            <input type="text" name="guest_name" placeholder="Your Name" required><br>
            <input type="date" name="check_in" required><br>
            <input type="date" name="check_out" required><br>
            <button type="submit">Confirm Booking</button>
        </form>
    `;
}

function submitBooking(event, roomId) {
    event.preventDefault();
    const form = event.target;
    const data = {
        room: roomId,
        guest_name: form.guest_name.value,
        check_in: form.check_in.value,
        check_out: form.check_out.value
    };

    fetch("/api/bookings/", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-CSRFToken": getCSRFToken()
        },
        body: JSON.stringify(data)
    })
    .then(res => {
        if (res.ok) {
            alert("Booking Confirmed!");
            // hide the form after booking
            document.getElementById(`form-${roomId}`).innerHTML = "";
            fetchRooms();
        } else {
            alert("Booking Failed.");
        }
    });
}

