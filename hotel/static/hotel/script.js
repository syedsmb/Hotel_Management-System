document.addEventListener("DOMContentLoaded", () => {
    fetchRooms();
});

function fetchRooms() {
    fetch("/api/rooms/")
        .then(res => res.json())
        .then(rooms => {
            const roomsDiv = document.getElementById("rooms");
            roomsDiv.innerHTML = "";

            rooms.forEach(room => {
                const div = document.createElement("div");
                div.className = "room-card";

                div.innerHTML = `
                    <img src="${room.image}" alt="Room ${room.number}">
                    <h3>Room ${room.number}</h3>
                    <p>Type: ${room.type}</p>
                    <p>Price: ₹${room.price}</p>
                    <p>${room.is_available ? '✅ Available' : '❌ Booked'}</p>
                    ${room.is_available ? `<button onclick="showBookingForm(${room.id})">Book Now</button>` : ''}
                    <div id="form-${room.id}" class="booking-form" style="display:none;">
                        <form onsubmit="submitBooking(event, ${room.id}, '${room.number}', '${room.price}')">
                            <input type="hidden" name="room" value="${room.id}">
                            <input type="text" name="guest_name" placeholder="Your Name" required><br>
                            <input type="date" name="check_in" required><br>
                            <input type="date" name="check_out" required><br>
                            <button type="submit">Confirm Booking</button>
                            <button type="button" onclick="closeBookingForm(${room.id})">Close</button>
                        </form>
                    </div>
                `;
                roomsDiv.appendChild(div);
            });
        })
        .catch(err => {
            document.getElementById("rooms").innerHTML = `<p style="color:red;">Failed to load rooms.</p>`;
            console.error(err);
        });
}

function showBookingForm(roomId) {
    document.querySelectorAll(".booking-form").forEach(f => f.style.display = "none");
    document.getElementById(`form-${roomId}`).style.display = "block";
}

function closeBookingForm(roomId) {
    document.getElementById(`form-${roomId}`).style.display = "none";
}

function getCSRFToken() {
    return document.querySelector('meta[name="csrf-token"]').getAttribute('content');
}

function submitBooking(event, roomId, roomNumber, roomPrice) {
    event.preventDefault();
    const form = event.target;
    const formData = new FormData(form);

    fetch("/api/bookings/", {
        method: "POST",
        headers: {
            "X-CSRFToken": getCSRFToken()
        },
        body: formData
    })
    .then(res => {
        console.log("Booking POST response:", res.status);
        if (!res.ok) throw new Error("Booking failed");
        return res.json();
    })
    .then(() => {
        const params = new URLSearchParams({
            room: roomNumber,
            price: roomPrice,
            guest: formData.get("guest_name"),
            check_in: formData.get("check_in"),
            check_out: formData.get("check_out")
        });
        window.location.href = `/booking-confirmation/?${params.toString()}`;
    })
    .catch(err => {
        alert("❌ Booking failed.");
        console.error(err);
    });
}

