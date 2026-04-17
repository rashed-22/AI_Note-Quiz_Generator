import streamlit as st
from api_calling import note_generator, audio_transcription, quiz_generator
from PIL import Image


# Main section
st.title("Note Summary and Quiz Generator")
st.markdown("Upload upto 3 images to generate note summery and quizzes")
st.divider()

# Sidebar Section
with st.sidebar:
    st.header("Controls")
    images = st.file_uploader(
        "Upload the photos of your note",
        type=["jpg", "jpeg", "png"],
        accept_multiple_files=True
    )

    # Pillow images
    pillow_image = [Image.open(image) for image in images]

    if images:
        if len(images) > 3:
            st.error("Please upload a maximum of 3 images")
        else:
            st.subheader("Uploaded images")
            col = st.columns(len(images))

            for i, img in enumerate(images):
                with col[i]:
                    st.image(img)

    # Difficulty
    selected_option = st.selectbox(
        "Enter the difficulty level of your quiz",
        ("Easy", "Medium", "Hard"),
        index = None
    )
  
    # Button
    pressed = st.button("Click the button to initiate AI", type="primary")

# Main Section
if pressed:
    if not images:
        st.error("You must upload at least one image")
    if not selected_option:
        st.error("You must select a difficulty level for your quiz")

    # Container
    if images and selected_option:
        #note container
        with st.container(border=True):
            st.subheader("Your note")
            #replaced by API call
            with st.spinner("AI is writing notes for you"):
                generated_notes = note_generator(pillow_image)
                st.markdown(generated_notes)


        #audio transcript
        with st.container(border=True):
            st.subheader("Audio Transcription")
            #replaced by API call
            with st.spinner("AI is transcribing the notes for you"):

                # Removing markdown syntax
                generated_notes = generated_notes.replace("#", "")
                generated_notes = generated_notes.replace("*", "")
                generated_notes = generated_notes.replace("-", "")
                generated_notes = generated_notes.replace("_", "")

                audio_transcript = audio_transcription(generated_notes)
                st.audio(audio_transcript)


        #quiz container
        with st.container(border=True):
            st.subheader(f"Quiz :green[({selected_option})] Difficulty")
            #replaced by API call
            with st.spinner("AI is generating quizzes for you"):
                quizzes = quiz_generator(pillow_image, selected_option)
                st.markdown(quizzes)



