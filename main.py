from pyscript import document

def operation(event):
    try:
        English = float(document.getElementById("num1").value)
        Math = float(document.getElementById("num2").value)
        Science = float(document.getElementById("num3").value)
        Social = float(document.getElementById("num4").value)
        PE = float(document.getElementById("num5").value)
        ICT = float(document.getElementById("num6").value)
    except:
        document.getElementById("text").innerHTML = "Invalid input"
        return

    gwa = (English + Math + Science + Social + PE + ICT) / 6
    document.getElementById("text").innerHTML = f"GWA: {gwa:.2f}"


def information(event):
    club = document.getElementById("club").value
    info_box = document.getElementById("info")
    output = document.getElementById("clubinfo")

    info_box.style.display = "block"

    if club == "choose" or club == "":
        output.innerHTML = "Please select a club to see its description."

    elif club == "art":
        output.innerHTML = (
            "Art Club\n"
            "A creative space for students who love drawing, painting, and visual arts. "
            "Members explore different art styles, techniques, and express ideas through creativity."
        )

    elif club == "french":
        output.innerHTML= (
            "French Club\n"
            "A club for students interested in French language and culture. "
            "Activities include basic language practice, cultural discussions, and fun learning games."
        )

    elif club == "business":
        output.innerHTML = (
            "Business Club\n"
            "Focused on entrepreneurship, leadership, and financial literacy. "
            "Members learn how businesses work through discussions, projects, and real-world examples."
        )

    elif club == "robotics":
        output.innerHTML = (
            "Robotics Club\n"
            "A hands-on club where students design, build, and program robots. "
            "Perfect for those interested in engineering, coding, and problem-solving."
        )

    elif club == "theatre":
        output.innerHTML = (
            "Theatre Club\n"
            "For students who enjoy acting, stage performance, and storytelling. "
            "Members participate in plays, skits, and learn stage confidence and expression."
        )

    elif club == "journalism":
        output.innerHTML = (
            "Journalism Club\n"
            "A club dedicated to writing, reporting, and media. "
            "Students create articles, school news, and develop strong communication skills."
        )

    elif club == "philosophy":
        output.innerHTML = (
            "Philosophy Club\n"
            "A discussion-based club that explores deep questions about life, ethics, and thinking. "
            "Members practice critical thinking, debate, and logical reasoning."
        )
    return;