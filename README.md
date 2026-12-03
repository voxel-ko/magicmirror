# Installation

Clone the repo

``` bash
git clone https://github.com/voxel-ko/magicmirror.git
```

Change into the newly created `magicmirror` directory

``` bash
cd magicmirror
```

Create a python virtual environment and install dependencies

``` bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
npm run build
```

# Running the mirror program

``` bash
npm run start
```

# Configuration

To create the default config.json file, run:
``` bash
python3 magicmirror/config.py
```

## Calendar Events
Place any `.ics` file in the  `magicmirror/static` directory in order to have events show up

## Config File
latitude/longitude:
- auto
- value

`auto` uses https://ip-api.com/ to get latitude and longitude through http for free

timezone:
- auto
- value

`auto` uses https://ip-api.com/ to get latitude and longitude through http for free

speed_unit:
- kmh
- ms

temperature_unit:
- celsius
- fahrenheit
