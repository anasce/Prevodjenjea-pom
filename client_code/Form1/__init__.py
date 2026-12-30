from ._anvil_designer import Form1Template
from anvil import *
import anvil.media
from .. import Prevodilac

class Form1(Form1Template):
  def __init__(self, **properties):
    self.init_components(**properties)

    # Dugme za brisanje teksta (kanta za smeće)
    self.obrisi_btn = Button(text="", icon="fa:trash", tooltip="Obriši sve", role="outlined-button")
    self.obrisi_btn.set_event_handler("click", self.obrisi_tekst)

    # Dugme za učitavanje .txt fajla
    self.upload_loader = FileLoader(
      text="Učitaj .txt",
      file_types=".txt",
      icon="fa:upload",
      role="outlined-button"
    )
    self.upload_loader.set_event_handler("change", self.ucitaj_txt)

    # Dugme za kopiranje rezultata
    self.kopiraj_btn = Button(text="Kopiraj", icon="fa:copy", role="outlined-button")
    self.kopiraj_btn.set_event_handler("click", self.kopiraj_tekst)

    # Dugme za preuzimanje .txt fajla
    self.download_btn = Button(
      text="Preuzmi .txt",
      icon="fa:download",
      role="outlined-button",
      enabled=False
    )
    self.download_btn.set_event_handler("click", self.preuzmi_txt)

    # Dugme za brojanje karaktera, slova i riječi (ikona grafikona)
    self.broji_btn = Button(
      text="",
      icon="fa:bar-chart",
      tooltip="Izbroj karaktere, slova i riječi",
      role="outlined-button"
    )
    self.broji_btn.set_event_handler("click", self.klik_brojac)

    # Panel sa svim dugmadima u jednom redu
    dugmad_panel = FlowPanel()
    dugmad_panel.add_component(self.upload_loader)
    dugmad_panel.add_component(self.obrisi_btn)
    dugmad_panel.add_component(self.kopiraj_btn)
    dugmad_panel.add_component(self.download_btn)
    dugmad_panel.add_component(self.broji_btn)
    self.content_panel.add_component(dugmad_panel)

    # Labela za statistiku (skrivena dok se ne klikne na ikonu)
    self.brojac_label = Label(text="", foreground="#666666", visible=False)
    self.vrijeme_prevoda = None
    self.content_panel.add_component(self.brojac_label)


  def ucitaj_txt(self, file, **event_args):
    if not file:
      return
    try:
      sadrzaj = file.get_bytes().decode("utf-8")
    except Exception:
      sadrzaj = file.get_bytes().decode("windows-1250", errors="replace")
    self.text_area_1.text = sadrzaj
    self.text_area_2.text = ""
    self.vrijeme_prevoda = None
    self.download_btn.enabled = False
    self.brojac_label.text = ""
    self.brojac_label.visible = False
    Notification(f"Učitan fajl: {file.name}", timeout=2).show()

  def klik_brojac(self, **event_args):
    self.azuriraj_brojac(self.text_area_2.text)

  def azuriraj_brojac(self, tekst):
    br_karaktera = len(tekst)
    br_slova = sum(1 for c in tekst if c.isalpha())
    br_rijeci = len(tekst.split()) if tekst.strip() else 0
    statistika = f"{br_karaktera} karaktera | {br_slova} slova | {br_rijeci} riječi"
    if self.vrijeme_prevoda is not None:
      statistika += f" | {self.vrijeme_prevoda}s"
    self.brojac_label.text = statistika
    self.brojac_label.visible = True

  def obrisi_tekst(self, **event_args):
    self.text_area_1.text = ""
    self.text_area_2.text = ""
    self.vrijeme_prevoda = None
    self.download_btn.enabled = False
    self.brojac_label.text = ""
    self.brojac_label.visible = False
    self.upload_loader.clear()

  def kopiraj_tekst(self, **event_args):
    if not self.text_area_2.text:
      return
    self.text_area_2.select()
    try:
      import anvil.js
      anvil.js.window.document.execCommand("copy")
      Notification("Tekst je kopiran!", timeout=2).show()
    except Exception:
      Notification("Označen tekst — pritisni Ctrl+C.", timeout=3).show()

  def preuzmi_txt(self, **event_args):
    if not self.text_area_2.text:
      return
    fajl = anvil.BlobMedia("text/plain; charset=utf-8", self.text_area_2.text.encode("utf-8"), name="ijekavski_prevod.txt")
    anvil.media.download(fajl)

  @handle("button_1", "click")
  def button_1_click(self, **event_args):
    if not self.text_area_1.text.strip():
      return

    self.button_1.enabled = False
    self.download_btn.enabled = False
    self.brojac_label.text = ""
    self.brojac_label.visible = False
    result, dt = Prevodilac.ijekavizuj_tekst(self.text_area_1.text)
    self.vrijeme_prevoda = dt
    self.text_area_2.text = result
    self.download_btn.enabled = bool(result.strip())
    self.button_1.enabled = True
