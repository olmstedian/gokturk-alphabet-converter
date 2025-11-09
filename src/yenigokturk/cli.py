# src/yenigokturk/cli.py
import click
import unicodedata
import sys
from . import transliterate, get_supported_chars, is_supported
from .reverse import reverse_transliterate

@click.command()
@click.argument("metin", nargs=-1)
@click.option("--sep", default=" ", show_default=True, help="Kelimeler arası ayırıcı")
@click.option("--nfc/--no-nfc", default=True, show_default=True, help="Unicode NFC normalizasyonu uygula")
@click.option("--reverse", is_flag=True, help="Girdi Yeni Göktürk ise Latin'e çevir")
@click.option("--check", is_flag=True, help="Desteklenen karakterleri kontrol et")
@click.option("--list-chars", is_flag=True, help="Desteklenen karakterleri listele")
@click.option("--version", is_flag=True, help="Versiyon bilgisini göster")
def main(metin, sep, nfc, reverse, check, list_chars, version):
    """Yeni Göktürk - Latin Türkçe ↔ Yeni Göktürk rûnları çevirici"""
    
    if version:
        click.echo("yeni-gokturk v0.1.0")
        return
    
    if list_chars:
        chars = sorted(get_supported_chars())
        click.echo("Desteklenen karakterler:")
        click.echo(" ".join(chars))
        return
    
    if not metin:
        # Read from stdin if no arguments provided
        try:
            text = click.get_text_stream('stdin').read().strip()
        except KeyboardInterrupt:
            click.echo("\nİptal edildi.", err=True)
            sys.exit(1)
    else:
        text = " ".join(metin)
    
    if not text:
        click.echo("Lütfen çevrilecek metin girin.", err=True)
        sys.exit(1)
    
    try:
        if check:
            if is_supported(text):
                click.echo("✓ Metin tamamen desteklenen karakterlerden oluşuyor.")
            else:
                unsupported = [c for c in text if not c.isspace() and c.lower() not in get_supported_chars()]
                click.echo(f"✗ Desteklenmeyen karakterler: {', '.join(set(unsupported))}")
            return
        
        if reverse:
            out = reverse_transliterate(text)
        else:
            out = transliterate(text, normalize=nfc)
        
        if sep != " ":
            out = sep.join(out.split(" "))
        
        if nfc:
            out = unicodedata.normalize("NFC", out)
        
        click.echo(out)
        
    except Exception as e:
        click.echo(f"Hata: {e}", err=True)
        sys.exit(1)

if __name__ == "__main__":
    main()