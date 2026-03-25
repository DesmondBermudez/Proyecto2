import sys
import os

import streamlit.web.bootstrap

sys.path.append(os.path.join(os.path.dirname(__file__), '..'))

streamlit.web.bootstrap.run(r"..\dashboard\app.py", '', [],'')

