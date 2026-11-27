import streamlit as st
import random

# App title
st.title("🎄 Secret Santa Generator")

# Collect participant names
text = st.text_area("Enter names separated by commas")
names = [name.strip() for name in text.split(",")]

# Draw names
if st.button("🎁 Draw names"):

    # Validate names
    if len(names) < 2 or "" in names or len(set(names)) != len(names):
        st.error("Enter at least two unique names.")

    else:
        receivers = names.copy()
        random.shuffle(receivers)

        # Prevent self-matching
        valid = False

        while valid == False:
            valid = True

            for i in range(len(names)):
                if names[i] == receivers[i]:
                    valid = False

            if valid == False:
                random.shuffle(receivers)

        # Create dictionary
        assignments = {}

        for i in range(len(names)):
            assignments[names[i]] = receivers[i]

        # Display results
        st.subheader("Secret Santa Results")

        for name in assignments:
            st.write(name, "→", assignments[name])

        st.success("Happy holidays! 🎄")
