// Add event listener to submit button
document.querySelector('input[type="submit"]').addEventListener('click', function() {
    // Get user input
    var userInput = document.querySelector('input[type="text"]').value;
    // Send request to server to generate concept
    fetch('/', {
        method: 'POST',
        headers: {
            'Content-Type': 'application/json'
        },
        body: JSON.stringify({ user_input: userInput })
    })
    .then(response => response.json())
    .then(data => console.log(data))
    .catch(error => console.error(error));
});