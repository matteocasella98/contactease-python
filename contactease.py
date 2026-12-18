
class Contatto:
  """
  Questa classe rappresenta un generico contatto con gli attributi base (nome, cognome, numero di telefono)
  """

  def __init__(self,nome,cognome,numero):


    """
    a,b (string) = nome e cognome del contatto
    number(int) = numero di telefono


    """

    self.nome = nome
    self.cognome = cognome
    self.numero = numero


  def to_dict(self):
    """
    metodo che converte un'istanza di Contatto in un dizionario
    """

    return {
        "nome": self.nome,
        "cognome": self.cognome,
        "numero": self.numero
    }



  def __repr__(self):
    """
    Sovrascrizione del metodo print per stampare le informazioni relative al contatto
    """

    info = f"Nome: {self.nome} \nCognome: {self.cognome} \nNumero di telefono: {self.numero}\n"
    return info


from json.decoder import JSONDecodeError
import json
import os

class GestoreContatti:
  """
  Questa classe rappresenta il gestore della rubrica contenente tutti i metodi per operare sui contatti
  """


  def __init__(self, file_path = "rubrica.json"): #costruttore della classe GestoreContatti
    """
    costruttore per inizializzare un'istanza di GestoreContatti impostando il percorso del file json che utilizzeremo per tutte le operazioni
    e per caricare i contatti esistenti
    file_path rappresenta il percorso del file json che di default è "rubrica.json"
    """

    self.file_path = file_path #salviamo nell'oggetto il percorso del file in cui salvare e caricare i contatti
    self.contatti = [] #inizializziamo a lista vuota
    self.carica_contatti() #richiamiamo il metodo definito più sotto per caricare il file json con i contatti salvati



  def incipit(self):
    """
    metodo che stampa il messaggio di benvenuto all'inizio del programma
    """

    return ("***********************************************\n"
        "Benvenuto in ContactEase Solutions!\n"
        "***********************************************"
    )



  def validazione_singolo_campo(self, campo):
    """
    verifica la validità dell'input singolo dell'utente
    prende in input la stringa corrispondente al campo da modificare
    ritorna la stringa corrispondente al valore modificato
    """

    while True:
      valore = input(f"Inserisci il nuovo {campo}: ").strip()
      if campo in ['nome', 'cognome']:
        if valore.isalpha():
          return valore
        else:
          print(f"{campo} non valido. Inserisci solo lettere senza spazi o numeri.")
      elif campo == 'numero':
        if valore.isdigit() and len(valore) == 10:
          return valore
        else:
          print("Numero non valido. Deve contenere esattamente 10 cifre.")
      else:
        print("Campo sconosciuto.")
        return None



  def validazione_input(self):
    """
    metodo che verifica la validità dell'input inserito dall'utente quando desidera aggiungere un nuovo contatto
    """
    while True:
      input_utente = input("Inserisci nome, cognome e numero separati da spazio: ")
      parti = input_utente.split()
      if len(parti) != 3:
        print("Devi inserire esattamente 3 elementi!")
        continue
      nome, cognome, numero = parti
      if not nome.isalpha():
        print("Il nome deve contenere solo lettere!")
        continue
      if not cognome.isalpha():
        print("Il cognome deve contenere solo lettere!")
        continue
      if not numero.isdigit():
        print("Il numero deve contenere solo cifre!")
        continue
      if len(numero) != 10:
        print("Il numero deve contenere esattamente 10 cifre!")
        continue
      return Contatto(nome, cognome, numero)



  def chiedi_conferma(self, messaggio):
    """
    metodo per chiedere all'utente di scegliere se confermare o no una determinata operazione
    prende come argomento il messsaggio da mostrare all'utente
    ritorna un booleano: True se l'utente risponde positivamente, False altrimenti
    """

    while True:
      risposta = input(messaggio).strip().lower()
      if risposta in ['s', 'n']:
        return risposta == 's'
      print("Risposta non valida, inserisci 'S' per sì o 'N' per no.")



  def scegli_campo_modifica(self):
    """
    metodo per permettere all'utente di scegliere che campo modificare attraverso un menù, utilizzato nel metodo modifica_contatto
    ritorna l'intero corrispondente alla selezione
    """

    print("Quale campo vuoi modificare?")
    print("[1] Nome")
    print("[2] Cognome")
    print("[3] Numero")

    while True:
      try:
        scelta = int(input("Inserisci il numero corrispondente al campo: "))
        if scelta in [1, 2, 3]:
          return scelta
        else:
          print("Scelta non valida, riprova.")
      except ValueError:
        print("Per favore inserisci un numero valido.")



  def stampa_lista_contatti(self, lista_contatti):
    """
    metodo che stampa la lista dei contatti formattata con indice
    """

    if not lista_contatti:
      print("La lista dei contatti è vuota.")
    else:
      for i, contatto in enumerate(lista_contatti, start=1):
        print(f"\n{i}. {contatto}")



  def seleziona_contatto_dalla_lista(self, lista_contatti):
    """
    metodo per permettere all'utente di selezionare un contatto all'interno di una lista
    lista_contatti è la lista dei contatti da cui scegliere
    ritorna il contatto selezionato oppure None se la selezione non è valida
    """

    if not lista_contatti:
      print("Nessun contatto disponibile per la selezione.")
      return None
    print("Seleziona un contatto:")
    self.stampa_lista_contatti(lista_contatti)
    while True:
      try:
        scelta = int(input("Inserisci il numero corrispondente al contatto: "))
        if 1 <= scelta <= len(lista_contatti):
          return lista_contatti[scelta - 1] #-1 perchè l'indicizzazione della lista parte da 0
        else:
          print("Scelta non valida, riprova.")
      except ValueError:
        print("Per favore inserisci un numero valido.")



  def cerca_contatto(self):
    """
    metodo che permette all'utente di ricercare un determinato contatto
    utilizzando una sottostringa del nome, del cognome oppure il numero per intero
    ritorna e stampa tutti i match trovati
    """
    ricerca = input("Inserisci nome, cognome o numero da cercare: ").strip()
    if not self.contatti:
      print("La rubrica è vuota")
      return

    contatti_trovati = [] #inizializziamo lista in cui andranno tutti i match trovati
    ricerca_lower = ricerca.lower()

    for contatto in self.contatti:
      nome_match = ricerca_lower in contatto.nome.lower()
      cognome_match = ricerca_lower in contatto.cognome.lower()
      numero_match = ricerca == str(contatto.numero) #ricerca esatta per numero, per sottostringa invece per nome e cognome

      if nome_match or cognome_match or numero_match:
        contatti_trovati.append(contatto)

    if contatti_trovati:
      print(f"\nSono stati trovati {len(contatti_trovati)} contatti:\n")
      self.stampa_lista_contatti(contatti_trovati)
    else:
      print("\nNessun contatto trovato!")

    return contatti_trovati #per riutilizzare il metodo nella modifica e nell'eliminazione



  def carica_contatti(self): # all'avvio del programma carica il file rubrica com'è stato salvato durante l'ultimo utilizzo
    """
    metodo che carica i contatti dal json indicato in self.file_path e
    riempie la lista self.contatti con oggetti Contatto
    """
    try:
      with open (self.file_path, 'r') as f: #apriamo "rubrica.json" in lettura
        dati = json.load(f) #leggiamo il contenuto json e lo convertiamo in dizionario
        self.contatti = [Contatto(**contatto) for contatto in dati] #trasformiamo ogni elemento dizionario della lista self.contatti in un oggetto Contatto
    except FileNotFoundError:
      self.contatti = [] #se il file non esiste inizializziamo a lista vuota
    except json.JSONDecodeError: #se il file esiste ma non è un json valido
      print("File rubrica corrotto! Caricata una lista vuota!")
      self.contatti = []



  def salva_contatti(self): #salva i contatti fino a questo momento aggiunti al file json rendendoli persistenti anche al prossimo avvio del programma
    """
    metodo che salva la lista self.contatti nel json indicaro in self.file_path e
    prima di scrivere converte ciascun oggetto Contatto in un dizionario
    """
    with open (self.file_path, "w") as file:
      json.dump([c.to_dict() for c in self.contatti], file, indent = 4) #per ogni oggetto contatto nella lista self.contatti chiamiamo il metodo todict() che converte l'oggetto Contatto in dizionario e con dump scriviamo la lista di dizionari nel file json



  def aggiungi_contatto(self):
    """
    metodo per aggiungere un nuovo contatto in rubrica
    """

    contatto = self.validazione_input()
    self.contatti.append(contatto)
    self.salva_contatti()
    print("\nContatto aggiunto con successo!")



  def modifica_campo(self, contatto, campo_scelto):
    """
    metodo che modifica un determinato campo di un contatto, utilizzato nel metodo modifica_contatto
    prende in input il contatto da modificare ed il numero corrispondente al campo da modificare di quel contatto
    """

    if campo_scelto == 1:
      nuovo_valore = self.validazione_singolo_campo('nome')
      contatto.nome = nuovo_valore
    elif campo_scelto == 2:
      nuovo_valore = self.validazione_singolo_campo('cognome')
      contatto.cognome = nuovo_valore
    elif campo_scelto == 3:
      nuovo_valore = self.validazione_singolo_campo('numero')
      contatto.numero = nuovo_valore



  def modifica_contatto(self):
    """
    metodo per modificare uno o più campi di un contatto esistente
    """
    contatti_trovati = self.cerca_contatto()
    if not contatti_trovati:
      print("Nessun contatto trovato da modificare.")
      return

    contatto_da_modificare = self.seleziona_contatto_dalla_lista(contatti_trovati)
    if not contatto_da_modificare:
      return

    if not self.chiedi_conferma(f"Sei sicuro di voler modificare \n{contatto_da_modificare}? (S/N): "):
      print("Modifica annullata.")
      return

    while True:
      campo = self.scegli_campo_modifica()
      self.modifica_campo(contatto_da_modificare, campo)

      if not self.chiedi_conferma("Vuoi modificare un altro campo? (S/N): "):
        break

    self.salva_contatti()
    print("Modifiche salvate con successo.")



  def elimina_contatto(self):
    """
    metodo per eliminare un contatto esistente previa conferma da parte dell'utente
    """
    contatti_trovati = self.cerca_contatto()
    if not contatti_trovati:
      print("Nessun contatto trovato da eliminare.")
      return

    contatto_da_eliminare = self.seleziona_contatto_dalla_lista(contatti_trovati)
    if not contatto_da_eliminare:
      return

    if self.chiedi_conferma(f"Sei sicuro di voler eliminare \n{contatto_da_eliminare}? (S/N): "):
      self.contatti.remove(contatto_da_eliminare)
      self.salva_contatti()
      print("Contatto eliminato con successo.")
    else:
      print("Eliminazione annullata.")



  def visualizza_contatti(self):
    """
    metodo per visualizzare l'intera rubrica ovvero tutti i contatti presenti in self.contatti
    se la rubrica è vuota, stampa a video un messaggio informativo
    """
    if not self.contatti:
      print("La rubrica è vuota")
      return
    self.stampa_lista_contatti(self.contatti)






if __name__ == "__main__":
    gestore = GestoreContatti() #creiamo un'istanza della classe GestoreContatti che utilizzeremo per richiamare i suoi metodi
    print(gestore.incipit()) #stampiamo la frase di benvenuto richiamando il metodo apposito
    
    while True:
        try:
            print(
                "\nInserisci il numero corrispondente all'operazione da effettuare: \n\n"
                "1) Aggiungi contatto\n"
                "2) Modifica contatto\n"
                "3) Cerca contatto\n"
                "4) Elimina contatto\n"
                "5) Visualizza contatti\n\n"
                "0) ESCI\n"
            )
            scelta = input("Scelta: ").strip() #prendiamo l'input e rimuoviamo gli spazi
            scelta_int = int(scelta) #convertiamo in intero
    
            if scelta_int == 0:
              print("\nPROGRAMMA TERMINATO")
              break
            elif scelta_int == 1:
                gestore.aggiungi_contatto()
            elif scelta_int == 2:
                gestore.modifica_contatto()
            elif scelta_int == 3:
                gestore.cerca_contatto()
            elif scelta_int == 4:
                gestore.elimina_contatto()
            elif scelta_int == 5:
                gestore.visualizza_contatti()
            else:
                print("Selezione non disponibile, inserisci un numero da 0 a 5.")
    
        except ValueError:
            print("Formato errato! Inserisci un numero valido o 0 per uscire.")
