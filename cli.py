import typer
from osint.modules.phone import lookup_phone
from osint.modules.email import lookup_email
from osint.modules.ip import lookup_ip
from osint.modules.username import lookup_username

app = typer.Typer(help="Modular OSINT Toolkit")

@app.command()
def phone(number: str):
    """Lookup phone number details."""
    lookup_phone(number)

@app.command()
def email(address: str):
    """Lookup email information."""
    lookup_email(address)

@app.command()
def ip(address: str):
    """Lookup IP address details."""
    lookup_ip(address)

@app.command()
def username(name: str):
    """Lookup username across platforms."""
    lookup_username(name)

def main():
    app()

if __name__ == "__main__":
    main()