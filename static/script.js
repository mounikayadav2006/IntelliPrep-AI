async function generateQuestion() {

    const domain = document.getElementById("domain").value;
    const difficulty = document.getElementById("difficulty").value;

    document.getElementById("question").innerHTML = "Generating AI Question...";
    document.getElementById("feedback").innerHTML = "";

    const response = await fetch("/generate_question", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            domain: domain,
            difficulty: difficulty
        })
    });

    const data = await response.json();

    document.getElementById("question").innerHTML = data.question;
}


async function submitAnswer() {

    const question = document.getElementById("question").innerText;
    const answer = document.getElementById("answer").value;

    if (answer.trim() === "") {
        alert("Please enter your answer first.");
        return;
    }

    document.getElementById("feedback").innerHTML = "Evaluating your answer...";

    const response = await fetch("/evaluate_answer", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify({
            question: question,
            answer: answer
        })
    });

    

    const data = await response.json();

document.getElementById("feedback").innerHTML = data.feedback;
}