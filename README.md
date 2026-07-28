# Invoice Generator

A Python tool that generates professional PDF invoices with automatic tax (TVA) and total calculations.

## The problem it solves

Every freelancer and small business needs to send invoices. Doing them by hand is slow and error-prone. This tool generates a clean, professional PDF in seconds — with all the maths done automatically.

## Features

- **Professional PDF output** — clean, ready-to-send invoices
- **Interactive** — enter the client name and services when you run it
- **Automatic calculations** — subtotal, TVA, and total computed for you
- **Clean money formatting** — amounts display as proper currency (e.g. 660.00 EUR)
- **Auto-named files** — each invoice saves under the client's name

## Demo

![Demo](invoice_demo.png)

## Built with

Python · `fpdf2` · `datetime`

## Usage

```
python3 invoice.py
```

Enter the client name, then add each service and price. Type `fin` to finish — the PDF is generated automatically.
