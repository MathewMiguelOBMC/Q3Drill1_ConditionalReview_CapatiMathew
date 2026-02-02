from pyscript import document, display

def Calculate(event=None):

    G1 = float(document.getElementById("Grade1").value)
    G2 = float(document.getElementById("Grade2").value)

    avg = (G1 + G2) / 2
    document.getElementById("Output").innerText = "The avg is: " + str(avg)

    if avg > 90 and avg < 100:
        output = "You passed."
    elif avg < 90 and avg > 80:
        output = "You barely passed."
    elif avg < 80:
        output = "You failed."
    else:
        output = "You're dumb."

    document.getElementById("OutputP").innerText = output
