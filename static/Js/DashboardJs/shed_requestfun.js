function receivedRequest() {
    const receivedData = document.getElementById("receivedrequestdata");
    const sentData = document.getElementById("sentrequestdata");

    // Remove the 'checkdisplay' class from receivedData
    receivedData.classList.remove("checkdisplay");

    // Add the 'checkdisplay' class to sentData
    sentData.classList.add("checkdisplay");
}


function sentRequest() {
    const receivedData = document.getElementById("receivedrequestdata");
    const sentData = document.getElementById("sentrequestdata");

    // Remove the 'checkdisplay' class from receivedData
    receivedData.classList.add("checkdisplay");

    // Add the 'checkdisplay' class to sentData
    sentData.classList.remove("checkdisplay");
}


document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.Acpt_btn').forEach(button => {
        button.addEventListener('click', function () {
            // Get the 'data-record-id' attribute value
            const recordId = this.getAttribute('data-record-id');

            const data = {
                shedule_id: recordId
            };

            fetch('/acceptshiftreq', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            })
                .then(response => {
                    if (response.ok) {
                        // Show success alert
                        alert('Shift request has been accepted!');
                        // Reload the page to reflect changes
                        window.location.reload();
                    } else {
                        return response.json().then(error => {
                            // Handle the error response
                            console.error('Error:', error.message);
                            alert('An error occurred: ' + error.message);
                        });
                    }
                })
                .catch(error => {
                    // Handle network or other errors
                    console.error('Error:', error);
                    alert('An unexpected error occurred.');
                });
        });
    });
});


document.addEventListener('DOMContentLoaded', () => {
    document.querySelectorAll('.dec_btn').forEach(button => {
      button.addEventListener('click', function() {
        // Get the 'data-record-id' attribute value
        const recordId = this.getAttribute('data-record-id');
            
            // Access the 'data-sender-id' attribute
        const senderId = this.getAttribute('data-sender-id');

        const idd_id = this.getAttribute("data-idd-id");
        const data = {
            shedule_id: recordId, 
            senderid: senderId,
            id_id:idd_id
        };

        fetch('/removeshiftreq', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        })
            .then(response => { 
                if (response.ok) {
                    // Show success alert
                    alert('Shift request has been declined!');
                    // Reload the page to reflect changes
                    window.location.reload();
                } else {
                    return response.json().then(error => {
                        // Handle the error response
                        console.error('Error:', error.message);
                        alert('An error occurred: ' + error.message);
                    });
                }
            })
            .catch(error => {
                // Handle network or other errors
                console.error('Error:', error);
                alert('An unexpected error occurred.');
            });
        });
    });
});
