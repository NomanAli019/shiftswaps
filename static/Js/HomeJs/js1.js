
  
  
  
  function checkFields() {
      var inputs = document.querySelectorAll("input[type='text']");
      var select = document.querySelector("select[name='staffing_agency']");
      var button = document.querySelector("button[type='submit']");

      var allFilled = true;
      inputs.forEach(function(input) {
        if (input.value.trim() === "") {
          allFilled = false;
        }
      });

      if (select.value === "#515566") {
        allFilled = false;
      }

      button.disabled = !allFilled;
    }

    // Event listeners for input fields and select
    document.addEventListener('DOMContentLoaded', function() {
      var inputs = document.querySelectorAll("input[type='text']");
      var select = document.querySelector("select[name='staffing_agency']");

      inputs.forEach(function(input) {
        input.addEventListener('input', checkFields);
      });

      select.addEventListener('change', checkFields);

      // Initial check
      checkFields();
    });
 

    document.addEventListener('DOMContentLoaded', function () {
        var emailField = document.querySelector("input[name='emaillogin']");
        var passwordField = document.querySelector("input[name='passwordlogin']");
        var loginButton = document.querySelector("button[type='submit']");
    
        function checkFields() {
            if (emailField.value.trim() !== "" && passwordField.value.trim() !== "") {
                loginButton.disabled = false;
            } else {
                loginButton.disabled = true;
            }
        }
    
        emailField.addEventListener('input', checkFields);
        passwordField.addEventListener('input', checkFields);
    
        // Initial check
        checkFields();
    });
    

    function handleSubmit() {
      const data = {
          first_name: document.getElementById('fname').innerText.split(': ')[1],
          last_name: document.getElementById('lname').innerText.split(': ')[1],
          email: document.getElementById('email').innerText.split(': ')[1],
          phone_number: document.getElementById('phnum').innerText.split(': ')[1],
          street_address: document.getElementById('streetnum').innerText.split(': ')[1],
          city: document.getElementById('city').innerText.split(': ')[1],
          state: document.getElementById('state').innerText.split(': ')[1],
          zip_code: document.getElementById('zipcod').innerText.split(': ')[1],
          company: document.getElementById('compa').innerText.split(': ')[1],
          shift: document.getElementById('shift').innerText.split(': ')[1],
          password: document.getElementById('password').innerText.split(': ')[1],

      };
  
      // Show the subscription modal
      showSubscriptionModal(data);
  }
  
  function showSubscriptionModal(data) {
      // Create the modal HTML dynamically
      const modalHtml = `
          <div id="subscription-modal" style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0, 0, 0, 0.5); display: flex; align-items: center; justify-content: center; z-index: 9999;">
              <div style="background: #fff; padding: 20px; border-radius: 8px; text-align: center; width: 400px;">
                  <h2>Select Your Subscription</h2>
                  <button onclick="selectSubscription(100, '100 Shifts')">100$ for up to 100 Shifts</button><br><br>
                  <button onclick="selectSubscription(160, '200 Shifts')">160$ for up to 200 Shifts</button><br><br>
                  <button onclick="selectSubscription(300, 'More than 300 Shifts')">300$ for up to 300 Shifts</button><br><br>
                  <button onclick="selectSubscription(500, 'More unlimited Shifts')">500$ for unlimited number of shifts</button><br><br>

                  <button onclick="selectSubscription(0, 'Free')">Free</button><br><br>
                  <button onclick="closeModal()">Cancel</button>
              </div>
          </div>
      `;
  
      // Append the modal to the body
      const modalElement = document.createElement('div');
      modalElement.innerHTML = modalHtml;
      document.body.appendChild(modalElement);
  
      // Store form data globally
      window.formData = data;
  }
  
  function selectSubscription(amount, description) {
      const dataWithSubscription = {
          ...window.formData,
          subscription_amount: amount,
          subscription_description: description,
      };
  
      // Close the modal
      closeModal();
  
      // Submit the data
      submitData(dataWithSubscription);
  }
  
  function closeModal() {
      const modal = document.getElementById('subscription-modal');
      if (modal) {
          modal.remove();
      }
  }
  
  function submitData(data) {
      fetch('/confirm', {
          method: 'POST',
          headers: {
              'Content-Type': 'application/json',
          },
          body: JSON.stringify(data),
      })
      .then(async (response) => {
        try {
          const responseData = await response.json();
      
          if (!response.ok) {
            throw new Error(responseData.message || 'An error occurred.');
          }
      
          if (responseData.subscription_url) {
            alert('You need to complete this trasaction within 10 minutes otherwise the payment will not be counted Thank you  !!!')
            window.location.href = responseData.subscription_url;
          } else if (responseData.redirect) {
            alert('Data submitted successfully!');
            window.location.href = responseData.redirect;
          }
          else {
            alert('Data submitted successfully!');
            window.location.href = '/login';
          }
        } catch (error) {
          console.error('Error:', error);
          alert('User Already Exits.');
        }
      })
      .catch((error) => {
        console.error('Network error:', error);
        alert('A network error occurred. Please check your connection.');
      });
  }
  

  function changeAgency(selectElement) {
    // Get the selected value
    let selectedAgency = selectElement.value;
    
    // Get the span where we need to update the value
    let agencySpan = document.getElementById("agency_name1");

    // Update the text only if an agency is selected
    if (selectedAgency) {
        agencySpan.textContent = selectedAgency;
    } else {
        agencySpan.textContent = "HC/HHA"; // Default value
    }
}