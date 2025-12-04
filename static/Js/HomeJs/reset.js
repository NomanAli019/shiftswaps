

function resetting(){
    var email = document.getElementById('resetemail').value;

    console.log("Email:", email);
    fetch('/reset_password', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify({ email: email }),
    })
    .then(response => response.json())
    .then(data => {
        if (data.success) {
            alert('Email sent successfully!');
        } else {
            alert('Failed to send email.');
        }
    })
    .catch((error) => {
        console.error('Error:', error);
    });
}
