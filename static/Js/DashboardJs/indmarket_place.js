document.addEventListener('DOMContentLoaded', function () {
    // Initialize global variables
    let public_userid = null;
    let public_jobid = null;
    let selectedRow = null;

    // Select all rows with the class 'marketsect2tds'
    const rows = document.querySelectorAll('.marketsect2tds[data-user-id][data-job-id]');
    if (rows.length === 0) {
        console.warn("No rows found with the specified selector.");
    }

    rows.forEach(row => {
        // Add a click event listener to each row
        row.addEventListener('click', function () {
            // Get the data-user-id and data-job-id attributes from the clicked row
            public_userid = this.getAttribute('data-user-id');
            public_jobid = this.getAttribute('data-job-id');

            // Log the data to the console
            console.log(`User ID: ${public_userid}, Job ID: ${public_jobid}`);

            // Remove the 'selected-row' class from the previously selected row, if any
            if (selectedRow) {
                selectedRow.classList.remove('selected-row');
            }

            // Add the 'selected-row' class to the clicked row
            this.classList.add('selected-row');

            // Update the selectedRow variable
            selectedRow = this;
        });
    });

    // Select the button and add a click event listener
    const sendDataBtn = document.getElementById('sendDataBtn');
    if (!sendDataBtn) {
        console.error("Button with ID 'sendDataBtn' not found.");
        return;
    }

    sendDataBtn.addEventListener('click', function () {
        // Show the confirmation prompt
        const confirmation = confirm(
            "You have to pay 1# for each shift data."
        );

        // If the user accepts the prompt, proceed with sending the data
        if (confirmation) {
            if (!public_userid || !public_jobid) {
                alert("Please select a shift before proceeding.");
                return;
            }

            const data = {
                userId: public_userid,
                jobId: public_jobid
            };

            // Send data to the route using fetch
            fetch('/indusersub', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(data)
            })
            .then(response => {
                if (!response.ok) {
                    return response.json().then(errorData => {
                        throw new Error(errorData.error || "An error occurred");
                    });
                }
                return response.json();
            })
            .then(responseData => {
                if (responseData.transaction_url) {
                    // Redirect user to PayPal transaction URL
                    window.location.href = responseData.transaction_url;
                } else if (responseData.message) {
                    // Show success message if present
                    alert(responseData.message);
                } else {
                    alert("Failed to retrieve transaction URL.");
                }
            })
            .catch((error) => {
                // Display the error message in an alert
                alert(error.message);
                console.error('Error:', error);
            });
            
        } else {
            // If the user cancels the prompt, do nothing
            console.log("Transaction canceled by the user.");
        }
    });
});

// Function to handle search input
function searchinpt() {
    // Get input values
    const cityState = document.getElementById('searchInput').value;
    const selectedValue = document.getElementById('scheduleDropdown').value;

    // Create payload
    const payload = {
        cityState: cityState,
        schedule: selectedValue || null,
    };

    // Send data to the backend
    fetch('/indmarketplace/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json',
        },
        body: JSON.stringify(payload),
    })
    .then(response => {
        if (!response.ok) {
            throw new Error('Network response was not ok');
        }
        return response.text(); // Fetch the rendered HTML
    })
    .then(html => {
        // Replace the current page's HTML with the new content
        document.open();
        document.write(html);
        document.close();
    })
    .catch(error => {
        console.error('Error:', error);
    });
}


function indupdateState() {
    let state = document.getElementById("stateInputf").value;
    
    fetch('/indupdate_state', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ state: state })
    })
    .then(response => response.json())
    .then(data => alert(data.message))
    .catch(error => console.error('Error:', error));
  }
  
  function indupdatezip() {
    let state = document.getElementById("statezip").value;
    
    fetch('/indupdate_zip', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ state: state })
    })
    .then(response => response.json())
    .then(data => alert(data.message))
    .catch(error => console.error('Error:', error));
  }
  
  function indupdatepass() {
    let state = document.getElementById("updatepass").value;
    
    fetch('/indupdate_pass', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ state: state })
    })
    .then(response => response.json())
    .then(data => alert(data.message))
    .catch(error => console.error('Error:', error));
  }