import web

urls = (
    '/', 'Index',
    '/parametros', 'Parametros'
    )

app = web.application(urls, globals())
render = web.template.render('templates/')

class Index:
    def GET(self):
        return render.index()

class Parametros:
    def GET(self):
        titulo = "Titulo desde Python"
        descripcion = """Lorem ipsum dolor sit amet consectetur adipiscing elit rhoncus, porttitor justo tincidunt euismod conubia sollicitudin lacus orci, primis ut turpis consequat cum mattis mollis. Sapien nec tristique penatibus cum suscipit phasellus interdum nisi aenean, praesent condimentum est augue in magnis facilisi eros, odio accumsan tellus varius dictumst volutpat hendrerit felis. Elementum accumsan tellus sollicitudin nostra mus laoreet, facilisi convallis lectus nisi sociis tempor tempus, placerat fermentum eu inceptos non. Eu habitant suspendisse vitae duis et sociosqu sapien morbi curabitur, natoque himenaeos nec sagittis tellus semper sed aliquet, justo praesent mollis fusce neque tincidunt penatibus tristique. Condimentum cum at mus nibh volutpat lobortis accumsan tempor urna nascetur, etiam nostra conubia lectus facilisi habitant suspendisse faucibus vehicula vulputate, congue himenaeos a parturient quam orci fermentum ligula varius. Ligula et per lacus sollicitudin mauris natoque erat suspendisse vestibulum ad, cras bibendum curabitur ullamcorper facilisis neque est metus lectus, fusce vitae leo sociosqu molestie penatibus etiam a nec."""
        return render.parametros(titulo, descripcion)

if __name__ == "__main__":
    app.run()