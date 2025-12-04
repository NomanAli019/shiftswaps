function section1home() {
      // Prevent form from refreshing the page

    // Get input values or set to null if empty
    let formData = new FormData();
    formData.append("need_assistance", document.getElementById("homesect1t1").value || null);
    formData.append("solve_problem", document.getElementById("homesect1t2").value || null);
    formData.append("description", document.getElementById("homesect1t3").value || null);
    formData.append("demo_text", document.getElementById("homesect1t4").value || null);
    formData.append("user_text", document.getElementById("homesect1t5").value || null);

    // Get image file (if selected)
    let imageInput = document.getElementById("homesect1t6");
    if (imageInput.files.length > 0) {
        formData.append("image", imageInput.files[0]);
    } else {
        formData.append("image", null);
    }

    // Send data to Flask backend
    fetch("/homesec1_update_content", {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => console.log("Response:", data))
    .catch(error => console.error("Error:", error));
}

function section2home() {
 // Prevent form from refreshing the page

    // Create FormData object
    let formData = new FormData();
    
    // Append text inputs (set to null if empty)
    formData.append("key_features", document.getElementById("homesect2t1").value || null);
    formData.append("simplicity", document.getElementById("homesect2t2").value || null);
    formData.append("interchange_faster", document.getElementById("homesect2t3").value || null);
    formData.append("description1", document.getElementById("homesect2t4").value || null);
    formData.append("excellent_streamlining", document.getElementById("homesect2t5").value || null);
    formData.append("description2", document.getElementById("homesect2t6").value || null);
    formData.append("communicate_better", document.getElementById("homesect2t7").value || null);
    formData.append("description3", document.getElementById("homesect2t8").value || null);

    // Get image file (if selected)
    let imageInput = document.getElementById("homesect2t9");
    if (imageInput.files.length > 0) {
        formData.append("image", imageInput.files[0]);
    }

    // Send data to Flask backend
    fetch("/homesec2_update_content", {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => console.log("Response:", data))
    .catch(error => console.error("Error:", error));
}


function section3home() {
    // Prevent form from refreshing the page

    // Create FormData object
    let formData = new FormData();
    
    // Append text inputs (set to null if empty)
    formData.append("shift_swaps", document.getElementById("homesect3t1").value || null);
    formData.append("description", document.getElementById("homesect3t2").value || null);

    // Get image file (if selected)
    let imageInput = document.getElementById("homesect3t3");
    if (imageInput.files.length > 0) {
        formData.append("image", imageInput.files[0]);
    }

    // Send data to Flask backend
    fetch("/homesec3_update_content", {
        method: "POST",
        body: formData
    })
    .then(response => response.json())
    .then(data => console.log("Response:", data))
    .catch(error => console.error("Error:", error));
}
