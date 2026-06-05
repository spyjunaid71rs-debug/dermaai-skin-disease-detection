import json
import numpy as np
import tensorflow as tf

from tensorflow.keras.models import (
    load_model
)

from tensorflow.keras.preprocessing import (
    image
)

from config import (
    MODEL_PATH,
    CLASS_NAMES_PATH
)

model = load_model(
    MODEL_PATH,
    compile=False
)

with open(
    CLASS_NAMES_PATH,
    "r"
) as f:
    class_names = json.load(f)


def predict_disease(
    file_contents
):

    temp_path = (
        "temp.jpg"
    )

    with open(
        temp_path,
        "wb"
    ) as f:
        f.write(
            file_contents
        )

    img = image.load_img(
        temp_path,
        target_size=(224,224)
    )

    img_array = (
        image.img_to_array(
            img
        )
    )

    img_array = (
        tf.keras.applications
        .efficientnet
        .preprocess_input(
            img_array
        )
    )

    img_array = np.expand_dims(
        img_array,
        axis=0
    )

    predictions = model.predict(
        img_array,
        verbose=0
    )[0]

    top_idx = np.argmax(
        predictions
    )

    disease = (
        class_names[top_idx]
    )

    confidence = round(
        float(
            predictions[top_idx]
            * 100
        ),
        2
    )

    return disease, confidence
