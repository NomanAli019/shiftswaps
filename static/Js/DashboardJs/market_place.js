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
            "If you dont have Subscription then You will have to Renew your subscription"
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
            fetch('/selectmarketplace', {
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
          .then(data => {
              if (data.offer) {
                  // Display the subscription modal
                  showSubscriptionModal(data);
              } else if (data.transaction_url) {
                  // Redirect to the transaction URL
                  window.location.href = data.transaction_url;
              } else {
                  alert(data.success || "Proposal sent successfully.");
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
  
  
  function showSubscriptionModal(data) {
      // Create the modal HTML dynamically
      const modalHtml = `
          <div id="subscription-modal" style="position: fixed; top: 0; left: 0; width: 100%; height: 100%; background: rgba(0, 0, 0, 0.5); display: flex; align-items: center; justify-content: center; z-index: 9999;">
              <div style="background: #fff; padding: 20px; border-radius: 8px; text-align: center; width: 400px;">
                  <h2>Select Your Subscription</h2>
                  ${data.offer.map(offer => `
                      <button onclick="selectSubscription(${offer.price}, '${offer.shifts} Shifts')">
                          ${offer.price}$ for ${offer.shifts}
                      </button><br><br>
                  `).join('')}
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
  
  // Function to handle subscription selection
  function selectSubscription(amount, description) {
      const dataWithSubscription = {
          ...window.formData,
          subscription_amount: amount,
          subscription_description: description,
      };
  
      // Close the modal
      closeModal();
  
      // Submit the data to the /renewsub route
      renewSubscription(dataWithSubscription);
  }
  
  // Function to close the modal
  function closeModal() {
      const modal = document.getElementById('subscription-modal');
      if (modal) {
          modal.remove();
      }
  }
  
  function renewSubscription(data) {
      fetch('/renewsub', {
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
                      alert('You need to complete this transaction within 10 minutes. Thank you!');
                      window.location.href = responseData.subscription_url;
                  } else if (responseData.redirect) {
                      alert('Subscription renewed successfully!');
                      window.location.href = responseData.redirect;
                  } else {
                      alert('Subscription renewed successfully!');
                  }
              } catch (error) {
                  console.error('Error:', error);
                  alert('An error occurred while renewing your subscription.');
              }
          })
          .catch((error) => {
              console.error('Network error:', error);
              alert('A network error occurred. Please check your connection.');
          });
  }
  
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
      fetch('/marketplace/', {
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
  
  //   function searchinpt() {
  //     // Get input value
  //     const cityState = document.getElementById('searchInput').value;
  
  //     // Get the selected value from the dropdown
  //     const selectedValue = document.getElementById('scheduleDropdown').value;
  
  //     // Create payload
  //     const payload = {
  //         cityState: cityState,
  //         schedule: selectedValue || null // Fallback to null if no dropdown option is selected
  //     };
  
  //     // Send data to the backend
  //     fetch('/marketplace/', {
  //         method: 'POST',
  //         headers: {
  //             'Content-Type': 'application/json',
  //         },
  //         body: JSON.stringify(payload),
  //     })
  //         .then(response => {
  //             if (!response.ok) {
  //                 throw new Error('Network response was not ok');
  //             }
  //             return response.text(); // Expect HTML response
  //         })
  //         .then(html => {
  //             // Update the page content dynamically
  //             const resultsContainer = document.getElementById('resultsContainer'); // Ensure this container exists
  //             resultsContainer.innerHTML = html;
  //         })
  //         .catch(error => {
  //             console.error('Error:', error);
  //         });
  // }
  