from flask import Flask, jsonify, render_template, request, redirect, url_for
import mysql.connector

app = Flask(__name__)

conn = mysql.connector.connect(
    host='localhost',
    user='root',
    password='',
    database='computadora',
    ssl_disabled=True
)

@app.route("/")
def index():
    return render_template('index.html')


@app.route("/computadora/")
def computadora_index():
    cur = conn.cursor()
    cur.execute("SELECT * FROM computadora")
    datos = cur.fetchall()
    cur.close()
    return render_template('computadora/index.html', lista_computadoras=datos)


@app.route("/computadora/agregar", methods=["GET", "POST"])
def agregar_computadora():
    if request.method == 'POST':
        cursor = conn.cursor()
        marca = request.form['ComMarca']
        modelo = request.form['ComModelo']
        procesador = request.form['ComProcesador']
        stock = request.form['ComStock']
        descripcion = request.form['ComDescripcion']

        cursor.execute("""
            INSERT INTO computadora(ComMarca, ComModelo, ComProcesador, ComStock, ComDescripcion) 
            VALUES(%s, %s, %s, %s, %s)
        """, (marca, modelo, procesador, stock, descripcion))

        conn.commit()
        return redirect(url_for('computadora_index'))
    else:
        return render_template('computadora/agregar.html')


@app.route("/computadora/editar/<string:codigo>", methods=["GET", "POST"])
def editar_computadora(codigo):
    if request.method == 'GET':
        cur = conn.cursor()
        cur.execute("SELECT * FROM computadora WHERE ComCodigo=%s", (codigo,))
        computadora = cur.fetchone()
        return render_template('computadora/editar.html', computadora=computadora)

    else:
        cursor = conn.cursor()
        marca = request.form['ComMarca']
        modelo = request.form['ComModelo']
        procesador = request.form['ComProcesador']
        stock = request.form['ComStock']
        descripcion = request.form['ComDescripcion']

        cursor.execute("""
            UPDATE computadora 
            SET ComMarca=%s, ComModelo=%s, ComProcesador=%s, ComStock=%s, ComDescripcion=%s 
            WHERE ComCodigo=%s
        """, (marca, modelo, procesador, stock, descripcion, codigo))

        conn.commit()
        return redirect(url_for('computadora_index'))


@app.route("/computadora/eliminar/<string:codigo>", methods=["GET", "POST"])
def eliminar_computadora(codigo):
    if request.method == 'GET':
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM computadora WHERE ComCodigo=%s", (codigo,))
        computadora = cursor.fetchone()
        return render_template('computadora/eliminar.html', computadora=computadora)

    else:
        cursor = conn.cursor()
        cursor.execute("DELETE FROM computadora WHERE ComCodigo=%s", (codigo,))
        conn.commit()
        return redirect(url_for('computadora_index'))


@app.route("/repuestos/")
def repuestos_index():
    cur = conn.cursor()
    cur.execute("SELECT * FROM repuestos")
    datos = cur.fetchall()
    cur.close()
    return render_template('repuestos/index.html', lista_repuestos=datos)


@app.route("/repuestos/agregar", methods=["GET", "POST"])
def repuestos_agregar_datos():
    if request.method == 'POST':
        cursor = conn.cursor()
        nombre = request.form['ProNombre']
        precio = request.form['ProPrecio']
        costo = request.form['ProCosto']
        stock = request.form['ProStock']
        descripcion = request.form['ProDescripcion']
        cursor.execute(
            "insert into repuestos(ProNombre, ProPrecio, ProCosto, ProStock, ProDescripcion) values(%s, %s, %s, %s, %s)",
            (nombre, precio, costo, stock, descripcion)
        )
        conn.commit()
        return redirect(url_for('repuestos_index'))
    elif request.method == 'GET':
        return render_template('repuestos/agregar.html')


@app.route("/repuestos/editar/<string:codigo>", methods=["GET", "POST"])
def repuestos_editar_datos(codigo):
    if request.method == 'GET':
        cur = conn.cursor()
        cur.execute("SELECT * FROM repuestos where ProCodigo=%s", (codigo,))
        repuesto = cur.fetchone()
        return render_template('repuestos/editar.html', repuesto=repuesto)
    elif request.method == 'POST':
        cursor = conn.cursor()
        nombre = request.form['ProNombre']
        precio = request.form['ProPrecio']
        costo = request.form['ProCosto']
        stock = request.form['ProStock']
        descripcion = request.form['ProDescripcion']
        cursor.execute(
            "update repuestos set ProNombre=%s, ProPrecio=%s, ProCosto=%s, ProStock=%s, ProDescripcion=%s where ProCodigo=%s",
            (nombre, precio, costo, stock, descripcion, codigo)
        )
        conn.commit()
        return redirect(url_for('repuestos_index'))


@app.route("/repuestos/eliminar/<string:codigo>", methods=["GET", "POST"])
def repuestos_eliminar_datos(codigo):
    if request.method == 'GET':
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM repuestos where ProCodigo=%s", (codigo,))
        repuesto = cursor.fetchone()
        return render_template('repuestos/eliminar.html', repuesto=repuesto)
    elif request.method == 'POST':
        cursor = conn.cursor()
        cursor.execute("delete from repuestos where ProCodigo=%s", (codigo,))
        conn.commit()
        return redirect(url_for('repuestos_index'))


if __name__ == "__main__":
    app.run(debug=True)