window.onload = function() {
  const startDate = document.getElementById('start_date');
  if (!startDate.value) {
      startDate.type = 'text';
      startDate.placeholder = 'Select Date';
  }
};

function confirmLogout(event) {
 
  event.preventDefault();

  const userConfirmed = confirm("Are you sure you want to log out?");
  
  if (userConfirmed) {
   
      window.location.href = "/logout";  
  } else {
      
      console.log("User canceled logout.");
  }
}



function show_sheduling_form() {
  const togglingButton = document.getElementById('toggleFormBtn');
  const formDisp = document.getElementById('addRecordForm');

  // Toggle the class that hides/shows the form
  if (formDisp.classList.contains('form-display')) {
    formDisp.classList.remove('form-display');  // Show the form
    togglingButton.innerText = 'Close Form';     // Change button text to "Close Form"
  } else {
    formDisp.classList.add('form-display');     // Hide the form
    togglingButton.innerText = 'Add Record';    // Change button text to "Add Record"
  }
}




// document.addEventListener('DOMContentLoaded', function () {
//   const form = document.getElementById('addRecordFormFields');
//   const submitButton = document.getElementById('shed_subbtn');

//   // Add an event listener for the form submission
//   form.addEventListener('submit', function (event) {
//     // Validate that all required fields are filled
//     const startDate = document.getElementById('startDate').value;
//     const endDate = document.getElementById('endDate').value;
//     const location = document.getElementById('location').value;
//     const hourlyRate = document.getElementById('hourlyRate').value;
//     const status = document.getElementById('status').value;
//     const description = document.getElementById('description').value;

//     // Check if all fields are filled
//     if (!(startDate && endDate && location && hourlyRate && status && description)) {
//       // Prevent form submission and show an alert
//       event.preventDefault();
//       alert("Please fill in all fields before submitting.");
//     }
//   });
// });


document.addEventListener('DOMContentLoaded', () => {
  function updateTime() {
    const now = new Date();
    const hours = now.getHours().toString().padStart(2, '0');
    const minutes = now.getMinutes().toString().padStart(2, '0');
    const seconds = now.getSeconds().toString().padStart(2, '0');
    const ampm = hours >= 12 ? 'PM' : 'AM';

    const formattedHours = (hours % 12 || 12).toString().padStart(2, '0');
    const timeString = `${formattedHours}:${minutes}:${seconds} ${ampm}`;
    document.getElementById('timestamp').textContent = timeString;
  }

  setInterval(updateTime, 1000);
  updateTime();
});


function updateState() {
  let state = document.getElementById("stateInputf").value;
  
  fetch('/update_state', {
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

function updatezip() {
  let state = document.getElementById("statezip").value;
  
  fetch('/update_zip', {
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

function updatepass() {
  let state = document.getElementById("updatepass").value;
  
  fetch('/update_pass', {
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