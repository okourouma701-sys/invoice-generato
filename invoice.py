from fpdf import FPDF
from datetime import datetime

class InvoicePDF(FPDF):
    def header(self):
        self.set_font('Helvetica', 'B', 22)
        self.cell(0, 15, 'FACTURE', new_x='LMARGIN', new_y='NEXT', align='C')
        self.ln(5)

def create_invoice(client_name, services, tva_rate=20):
    pdf = InvoicePDF()
    pdf.add_page()

    pdf.set_font('Helvetica', 'B', 11)
    pdf.cell(0, 7, 'Ousmane - Developpeur Python', new_x='LMARGIN', new_y='NEXT')
    pdf.set_font('Helvetica', '', 10)
    pdf.cell(0, 6, 'Automatisation & Analyse de donnees', new_x='LMARGIN', new_y='NEXT')
    pdf.ln(5)

    pdf.set_font('Helvetica', '', 11)
    pdf.cell(0, 7, 'Client: ' + client_name, new_x='LMARGIN', new_y='NEXT')
    today = datetime.now().strftime('%d/%m/%Y')
    pdf.cell(0, 7, 'Date: ' + today, new_x='LMARGIN', new_y='NEXT')
    pdf.ln(8)

    pdf.set_font('Helvetica', 'B', 11)
    pdf.cell(120, 10, 'Service', border=1)
    pdf.cell(60, 10, 'Prix (EUR)', border=1, new_x='LMARGIN', new_y='NEXT', align='R')

    pdf.set_font('Helvetica', '', 11)
    subtotal = 0
    for service, price in services:
        pdf.cell(120, 10, service, border=1)
        pdf.cell(60, 10, f'{price:.2f}', border=1, new_x='LMARGIN', new_y='NEXT', align='R')
        subtotal = subtotal + price

    tva = subtotal * tva_rate / 100
    total = subtotal + tva

    pdf.ln(5)
    pdf.set_font('Helvetica', '', 11)
    pdf.cell(120, 8, 'Sous-total:', align='R')
    pdf.cell(60, 8, f'{subtotal:.2f} EUR', new_x='LMARGIN', new_y='NEXT', align='R')
    pdf.cell(120, 8, 'TVA (' + str(tva_rate) + '%):', align='R')
    pdf.cell(60, 8, f'{tva:.2f} EUR', new_x='LMARGIN', new_y='NEXT', align='R')
    pdf.set_font('Helvetica', 'B', 12)
    pdf.cell(120, 10, 'TOTAL:', align='R')
    pdf.cell(60, 10, f'{total:.2f} EUR', new_x='LMARGIN', new_y='NEXT', align='R')

    filename = 'facture_' + client_name.replace(' ', '_') + '.pdf'
    pdf.output(filename)
    print('\nFacture creee: ' + filename)

# Interactive version
print('=== GENERATEUR DE FACTURE ===\n')
client_name = input('Nom du client: ')

services = []
while True:
    service = input('\nService (ou "fin" pour terminer): ')
    if service.lower() == 'fin':
        break
    price = float(input('Prix (EUR): '))
    services.append((service, price))

if len(services) == 0:
    print('Aucun service ajoute!')
else:
    create_invoice(client_name, services)