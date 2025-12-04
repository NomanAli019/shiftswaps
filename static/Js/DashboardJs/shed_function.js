document.addEventListener('DOMContentLoaded', function () {
  const statusElements = document.querySelectorAll('[id^="statusText-"]');
  statusElements.forEach(function (statusElement) {
    const statusValue = statusElement.textContent.trim().toLowerCase();
    if (statusValue === 'pending') {
      statusElement.className = 'marketsect2tdspendpend';
    } else if (statusValue === 'available') {
      statusElement.className = 'marketsect2tdspend';
    } else if (statusValue === 'approved') {
      statusElement.className = 'marketsect2tdspendappr';
    }
  });
});


document.addEventListener('DOMContentLoaded', function () {
  const updateButtons = document.querySelectorAll('.accept_btn');

  updateButtons.forEach(button => {
    button.addEventListener('click', function () {
      // Get the record ID from the button's data attribute
      const recordId = this.getAttribute('data-record-id');
      
      // Collect data from elements with unique IDs based on recordId
      const jobSchedulIdElement = document.getElementById(`schedule_jobid-${recordId}`);
      const dateElement = document.getElementById(`select-date-${recordId}`);
      const locationElement = document.getElementById(`location-up-${recordId}`);
      const hourlyRateElement = document.getElementById(`hourly_rate_up-${recordId}`);
      const scheduleStatusElement = document.getElementById(`schedule-status-${recordId}`);

      // Check if elements exist
      if (!jobSchedulIdElement || !dateElement || !locationElement || !hourlyRateElement || !scheduleStatusElement) {
        console.error('One or more elements are missing for record ID:', recordId);
        return;
      }

      // Collect values
      const job_schedul_id = jobSchedulIdElement.textContent.trim();
      const date = dateElement.value;
      const location = locationElement.value;
      const hourlyRate = hourlyRateElement.value;
      const scheduleStatus = scheduleStatusElement.value;

      // Create an object with the collected data
      const data = {
        job_schedul_id: job_schedul_id,
        date: date,
        location: location,
        hourlyRate: hourlyRate,
        scheduleStatus: scheduleStatus
      };

      // Send data to the route using fetch
      fetch('/UpdatingShedule', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json'
        },
        body: JSON.stringify(data)
      })
      .then(response => response.json())
      .then(data => {
        if (data.success) {
          console.log('Success:', data);
          // Reload the page after a successful response
          window.location.reload();
        } else {
          console.error('Failed to update schedule.');
        }
      })
      .catch((error) => {
        console.error('Error:', error);
      });
    });
  });
});



document.addEventListener('click', function (event) {
  if (event.target.classList.contains('decline_btn')) {
    const recordId = event.target.dataset.recordId;

    // Show a confirmation alert to the user
    const userConfirmed = confirm("Are you sure you want to remove this job?");
    
    // If the user selects "No", stop the function
    if (!userConfirmed) {
      console.log('User canceled the job removal.');
      return; // Exit the function
    }

    // Construct the payload for the request
    const data = {
      record_id: recordId
    };

    // Send the POST request to the server
    fetch('/RemoveShedule', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json', // Specify JSON format
      },
      body: JSON.stringify(data), // Convert payload to JSON string
    })
    .then(response => {
      if (!response.ok) {
        throw new Error(`HTTP error! Status: ${response.status}`);
      }
      return response.json(); // Parse the JSON response
    })
    .then(data => {
      if (data.success) {
        console.log('Success:', data);
        // Reload the page or update the UI dynamically
        window.location.reload();
      } else {
        console.error('Failed to remove the schedule. Error:', data.error || 'Unknown error');
      }
    })
    .catch(error => {
      console.error('Error:', error);
    });
  }
});
