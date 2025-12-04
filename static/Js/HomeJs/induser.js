document.addEventListener("DOMContentLoaded", function () {
    document.getElementById("userForm").addEventListener("submit", function (event) {
        event.preventDefault(); // Prevent normal form submission

        let formData = new FormData(this); // Get form data

        fetch("/indsubmit", {
            method: "POST",
            body: formData,
        })
        .then(response => response.json())
        .then(data => {
            if (data.status === "error") {
                alert(data.message); // Show alert if user exists or error occurs
            } else if (data.status === "success") {
                alert(data.message); // Show success alert
                window.location.href = data.redirect; // Redirect after success
            }
        })
        .catch(error => console.error("Error:", error));
    });
});


