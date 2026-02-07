# Importar
from flask import Flask, render_template, request, send_from_directory


app = Flask(__name__)

# Resultados del formulario
@app.route('/', methods=['GET','POST'])
def index():
    if request.method == 'POST':
        # obtener la imagen seleccionada
        selected_image = request.form.get('image-selector')
        text_top = request.form.get('text_top') # Asignación #2. Recepción del texto
        text_bottom = request.form.get('text_bottom')
        text_top_y = request.form.get('text_top_y')
        text_bottom_y = request.form.get('text_bottom_y') # Assignment #3. Receiving the text's positioning
        selected_color = request.form.get('selected_color')  # Asignación #3. Recepción del posicionamiento del texto
        

        return render_template('index.html', 
                               # Visualización de la imagen seleccionada
                               selected_image=selected_image, 

                               # Asignación #2. Visualización del texto
                                text_top = text_top,
                                text_bottom = text_bottom,
                                text_top_y = text_top_y,
                                text_bottom_y = text_bottom_y ,# Asignación #3. Visualización de la posición del texto
                                selected_color = selected_color#  Asignación #3. Visualización del color
                                 )
    else:
        # Mostrar la primera imagen por defecto
        return render_template('index.html', selected_image='logo.svg')


@app.route('/static/img/<path:path>')
def serve_images(path):
    return send_from_directory('static/img', path)

app.run(debug=True)


