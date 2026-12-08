from matplotlib.backends._backend_agg import RendererAgg, GCAgg

gc = GCAgg()
renderer = RendererAgg(100,100)


renderer.draw_rectangle(gc, 10, 10, 50, 50)
renderer._save_buffer("agg.raw")

