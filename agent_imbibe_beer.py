"""
Mark a beer as "Happily Imbibed" — keeps it in the database but moves it to
the bottom of the cellar view and marks it as consumed.

Usage: python agent_imbibe_beer.py <id> [notes] [--rating 4.5]

Changes the live site (the master), then refreshes the local cache and GitHub Pages.

Example:
  python agent_imbibe_beer.py 3
  python agent_imbibe_beer.py 3 "Fig and toffee" --rating 4.5
"""

import sys
import os

sys.path.insert(0, os.path.dirname(__file__))
import db
import remote

args = sys.argv[1:]
my_rating = None
if '--rating' in args:
    i = args.index('--rating')
    my_rating = float(args[i + 1])
    del args[i:i + 2]

if not args:
    print("Usage: python agent_imbibe_beer.py <id> [notes] [--rating 4.5]")
    sys.exit(1)

beer_id = int(args[0])
notes = args[1] if len(args) > 1 else None
remote.pull()
beer = db.get_beer(beer_id)

if not beer:
    print(f"No beer found with id={beer_id}")
    sys.exit(1)

if beer['date_imbibed']:
    print(f"'{beer['name']}' was already imbibed on {beer['date_imbibed']}")
    sys.exit(0)

remote.call('POST', f'/api/beers/{beer_id}/imbibe', {'notes': notes, 'my_rating': my_rating})
print(f"Happily Imbibed: '{beer['name']}' (id={beer_id})")

remote.pull()
remote.publish(f"Imbibe {beer['name']} ({beer['brewer']})")
