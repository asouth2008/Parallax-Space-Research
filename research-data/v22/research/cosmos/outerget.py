from flashget import *
url=Path('flash/belt.api.url').read_text().replace('7C20','7C5').replace('diameter%7CGT%7C5','a%7CGT%7C25%22%2C%22H%7CLT%7C5')
run({'outer.api':url})
