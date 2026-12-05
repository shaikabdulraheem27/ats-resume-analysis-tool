const resumeInput = document.getElementById("resume");
const fileName = document.getElementById("file-name");


resumeInput.addEventListener("change", (event) => {
    if (event.target.files.length > 0) {
        fileName.textContent = event.target.files[0].name;
    } else {
        fileName.textContent = "No file selected";
    }
});

//selected the form 
const form = document.querySelector("form");


form.addEventListener("submit", async (event) => {
    //prevent webpage to refresh
    event.preventDefault()


    //storing the resume from the form
    const takeresume = document.querySelector("#resume");
    const resume_file = takeresume.files[0]
    console.log("Number of files:", takeresume.files.length);

    //storing the jd from the form
    // Get JD from the form
    const takejd = document.querySelector("#jd");
    const jd_text = takejd.value;

    if (jd_text.trim() === "") {
        console.log("JD is empty");
    } else {
        console.log("JD is received");
    }



    //form validation //
    if (takeresume.files.length === 0) {
        alert("please upload your resume ");
        return;
    }

    if (jd_text.trim() === "") {
        alert("please paste your jod description");
        return;
    }



    //pack the file to perform fetch operation
    const formdata = new FormData()
    formdata.append("file", resume_file)
    formdata.append("jd", jd_text)
    console.log("resume and jd are packed")



    //performing fetch operation
    const response = await fetch("https://ats-resume-analysis-tool-backend.onrender.com/upload", {
        method: "POST",
        body: formdata

    });


    //displaying the output
    const result = await response.json();
    const scoreData = result.ats_resume_score
    //display the object value
    document.getElementById("ats-score").textContent = `ATS Score: ${scoreData.ats_score}/100`;

    document.getElementById("matched-skills").textContent = scoreData.matched_skills;
    document.getElementById("missing-skills").textContent = scoreData.missing_skills;

    console.log("execution is done");

    // Clear JD after successful submission
    takeresume.value = "";
    takejd.value = "";
    console.log("resume is removed")
    console.log("jd text is removed")



});






