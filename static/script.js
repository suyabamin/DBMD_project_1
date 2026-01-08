// Fetch all rooms and display in index.html
async function loadRooms() {
    let response = await fetch("/rooms");
    let rooms = await response.json();
    let container = document.getElementById("rooms-container");
    container.innerHTML = "";
    rooms.forEach(room => {
        container.innerHTML += `
        <div class="room-card">
            <h3>Room ${room.room_number} - ${room.room_type}</h3>
            <p>Capacity: ${room.capacity} | Price: ${room.price_per_night} BDT</p>
            <p>${room.description}</p>
            <button onclick="location.href='/room_detail.html?room_id=${room.room_id}'">View Details</button>
        </div>
        `;
    });
}

// Fetch particular room by ID
async function loadRoomDetail() {
    let params = new URLSearchParams(window.location.search);
    let room_id = params.get("room_id");
    let response = await fetch("/rooms");
    let rooms = await response.json();
    let room = rooms.find(r => r.room_id == room_id);
    if (!room) {
        document.getElementById("room-detail").innerHTML = "<p>Room not found!</p>";
        return;
    }
    document.getElementById("room-detail").innerHTML = `
        <h2>Room ${room.room_number} - ${room.room_type}</h2>
        <p>Capacity: ${room.capacity}</p>
        <p>Price per Night: ${room.price_per_night} BDT</p>
        <p>${room.description}</p>
        <button onclick="alert('Booking API not yet implemented')">Book Now</button>
    `;
}

// Admin - Load Users
async function loadUsers() {
    let response = await fetch("/users");
    let users = await response.json();
    let container = document.getElementById("users-container");
    container.innerHTML = "";
    users.forEach(user => {
        container.innerHTML += `<p>${user.full_name} | ${user.email} | ${user.role} | ${user.status}</p>`;
    });
}

// Admin - Load Rooms
async function loadAdminRooms() {
    let response = await fetch("/rooms");
    let rooms = await response.json();
    let container = document.getElementById("rooms-container");
    container.innerHTML = "";
    rooms.forEach(room => {
        container.innerHTML += `<p>${room.room_number} | ${room.room_type} | ${room.status}</p>`;
    });
}

// Call loadRooms if on index page
if (document.getElementById("rooms-container")) {
    loadRooms();
}

// Call loadRoomDetail if on room_detail page
if (document.getElementById("room-detail")) {
    loadRoomDetail();
}

// Call admin functions if on admin page
if (document.getElementById("users-container")) {
    loadUsers();
    loadAdminRooms();
}
