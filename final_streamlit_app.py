# {"nbformat":4,"nbformat_minor":0,"metadata":{"colab":{"provenance":[],"authorship_tag":"ABX9TyPO+6p7fghcEH0vCgrASbld"},"kernelspec":{"name":"python3","display_name":"Python 3"},"language_info":{"name":"python"}},"cells":[{"cell_type":"code","source":["!pip -q install streamlit joblib pandas\n"],"metadata":{"id":"dUA6amS-9t7h","executionInfo":{"status":"ok","timestamp":1769755773602,"user_tz":-330,"elapsed":6389,"user":{"displayName":"salvin Reji Jacob","userId":"10920322811109956610"}},"colab":{"base_uri":"https://localhost:8080/"},"outputId":"769d923a-7783-4c7e-9da9-ab9c03c79753"},"execution_count":1,"outputs":[{"output_type":"stream","name":"stdout","text":["\u001b[2K   \u001b[90m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\u001b[0m \u001b[32m9.1/9.1 MB\u001b[0m \u001b[31m75.7 MB/s\u001b[0m eta \u001b[36m0:00:00\u001b[0m\n","\u001b[2K   \u001b[90m━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\u001b[0m \u001b[32m6.9/6.9 MB\u001b[0m \u001b[31m96.9 MB/s\u001b[0m eta \u001b[36m0:00:00\u001b[0m\n","\u001b[?25h"]}]},{"cell_type":"code","source":["app_code = r\"\"\"\n","import streamlit as st\n","import pandas as pd\n","import joblib\n","\n","st.title(\"⚡ Electricity Usage Predictor\")\n","\n","# --- Inputs ---\n","hour = st.number_input(\"Hour\", min_value=0, max_value=23, value=18)\n","temp = st.number_input(\"Temperature_C\", min_value=-10.0, max_value=60.0, value=30.0)\n","hum = st.number_input(\"Humidity_%\", min_value=0.0, max_value=100.0, value=65.0)\n","\n","appliance = st.selectbox(\"Appliance_Type\", [\"AC\",\"Fan\",\"Lights\",\"Fridge\",\"Heater\",\"WashingMachine\"])\n","house = st.selectbox(\"House_Type\", [\"Apartment\",\"Villa\",\"IndependentHouse\"])\n","\n","occ = st.number_input(\"Occupants\", min_value=0.0, max_value=20.0, value=4.0)\n","weekend = st.selectbox(\"Weekend\", [\"No\",\"Yes\"])\n","solar = st.selectbox(\"Solar_Panel\", [\"No\",\"Yes\"])\n","\n","# --- Button style (optional) ---\n","st.markdown(\n","    '''\n","    <style>\n","    div.stButton > button:first-child { background-color: #FF0000; color: white; }\n","    </style>\n","    ''',\n","    unsafe_allow_html=True\n",")\n","\n","if st.button(\" Predict\"):\n","    try:\n","        model = joblib.load(\"model.pkl\")\n","        model_columns = joblib.load(\"columns.pkl\")  # list of columns used during training\n","\n","        # IMPORTANT: Use SAME feature names as training\n","        input_df = pd.DataFrame([{\n","            \"Hour\": hour,\n","            \"Temperature_C\": temp,\n","            \"Humidity_%\": hum,\n","            \"Appliance_Type\": appliance,\n","            \"House_Type\": house,\n","            \"Occupants\": occ,\n","            \"Weekend\": weekend,\n","            \"Solar_Panel\": solar\n","        }])\n","\n","        # One-hot encode ONLY the input row (NOT df)\n","        encoded = pd.get_dummies(\n","            input_df,\n","            columns=[\"Appliance_Type\",\"House_Type\",\"Weekend\",\"Solar_Panel\"],\n","            drop_first=True,\n","            dtype=int\n","        )\n","\n","        # Align columns to training columns\n","        encoded = encoded.reindex(columns=model_columns, fill_value=0)\n","\n","        pred = model.predict(encoded)[0]\n","        st.success(f\"✅ Predicted Electricity Usage (kWh): {pred:.2f}\")\n","\n","    except FileNotFoundError:\n","        st.error(\"❌ model.pkl / columns.pkl not found in /content. Upload them or generate them first.\")\n","    except Exception as e:\n","        st.error(f\"❌ Error: {e}\")\n","\"\"\"\n","\n","with open(\"app.py\", \"w\") as f:\n","    f.write(app_code)\n","\n","print(\"✅ app.py created\")\n"],"metadata":{"colab":{"base_uri":"https://localhost:8080/"},"id":"4RPrwfw794us","executionInfo":{"status":"ok","timestamp":1769755773618,"user_tz":-330,"elapsed":12,"user":{"displayName":"salvin Reji Jacob","userId":"10920322811109956610"}},"outputId":"410b95ad-489c-4f5c-86a8-97ccf0b53bd3"},"execution_count":2,"outputs":[{"output_type":"stream","name":"stdout","text":["✅ app.py created\n"]}]},{"cell_type":"code","source":["!pkill -f streamlit\n","!streamlit run app.py --server.port 8501 --server.address 0.0.0.0 \\\n","  --server.enableCORS false --server.enableXsrfProtection false \\\n","  > streamlit.log 2>&1 &\n"],"metadata":{"id":"GzCy101A9_78","executionInfo":{"status":"ok","timestamp":1769755773881,"user_tz":-330,"elapsed":261,"user":{"displayName":"salvin Reji Jacob","userId":"10920322811109956610"}}},"execution_count":3,"outputs":[]},{"cell_type":"code","source":["!tail -n 20 streamlit.log\n"],"metadata":{"id":"PrWLkx3k-E4E","executionInfo":{"status":"ok","timestamp":1769755774015,"user_tz":-330,"elapsed":132,"user":{"displayName":"salvin Reji Jacob","userId":"10920322811109956610"}}},"execution_count":4,"outputs":[]},{"cell_type":"code","source":["!wget -q https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64 -O cloudflared\n","!chmod +x cloudflared\n","!pkill -f cloudflared\n","\n","!./cloudflared tunnel --url http://127.0.0.1:8501 --no-autoupdate > cf.log 2>&1 &\n","!grep -o 'https://[-0-9a-z]*\\.trycloudflare.com' -m 1 cf.log\n"],"metadata":{"id":"fTUDrfaj-IWZ","executionInfo":{"status":"ok","timestamp":1769755775419,"user_tz":-330,"elapsed":1401,"user":{"displayName":"salvin Reji Jacob","userId":"10920322811109956610"}}},"execution_count":5,"outputs":[]},{"cell_type":"code","source":["!tail -n 50 streamlit.log\n","!tail -n 50 cf.log\n"],"metadata":{"colab":{"base_uri":"https://localhost:8080/"},"id":"ZmjVu30X-Y9u","executionInfo":{"status":"ok","timestamp":1769755780840,"user_tz":-330,"elapsed":329,"user":{"displayName":"salvin Reji Jacob","userId":"10920322811109956610"}},"outputId":"40af30cf-ac35-4990-846d-6db61909105e"},"execution_count":7,"outputs":[{"output_type":"stream","name":"stdout","text":["\n","Collecting usage statistics. To deactivate, set browser.gatherUsageStats to false.\n","\n","\n","  You can now view your Streamlit app in your browser.\n","\n","  URL: http://0.0.0.0:8501\n","\n","2026-01-30T06:49:36Z INF Thank you for trying Cloudflare Tunnel. Doing so, without a Cloudflare account, is a quick way to experiment and try it out. However, be aware that these account-less Tunnels have no uptime guarantee, are subject to the Cloudflare Online Services Terms of Use (https://www.cloudflare.com/website-terms/), and Cloudflare reserves the right to investigate your use of Tunnels for violations of such terms. If you intend to use Tunnels in production you should use a pre-created named tunnel by following: https://developers.cloudflare.com/cloudflare-one/connections/connect-apps\n","2026-01-30T06:49:36Z INF Requesting new quick Tunnel on trycloudflare.com...\n","2026-01-30T06:49:39Z INF +--------------------------------------------------------------------------------------------+\n","2026-01-30T06:49:39Z INF |  Your quick Tunnel has been created! Visit it at (it may take some time to be reachable):  |\n","2026-01-30T06:49:39Z INF |  https://trial-commitment-cocktail-range.trycloudflare.com                                 |\n","2026-01-30T06:49:39Z INF +--------------------------------------------------------------------------------------------+\n","2026-01-30T06:49:39Z INF Cannot determine default configuration path. No file [config.yml config.yaml] in [~/.cloudflared ~/.cloudflare-warp ~/cloudflare-warp /etc/cloudflared /usr/local/etc/cloudflared]\n","2026-01-30T06:49:39Z INF Version 2026.1.2 (Checksum e157c54e929cc289cbd53860453168c2fe3439eb55e2e965a56579252585d9c1)\n","2026-01-30T06:49:39Z INF GOOS: linux, GOVersion: go1.24.11, GoArch: amd64\n","2026-01-30T06:49:39Z INF Settings: map[ha-connections:1 no-autoupdate:true protocol:quic url:http://127.0.0.1:8501]\n","2026-01-30T06:49:39Z INF Generated Connector ID: b8f368b0-a7cf-4c38-bd69-19adf3749689\n","2026-01-30T06:49:39Z INF Initial protocol quic\n","2026-01-30T06:49:39Z INF ICMP proxy will use 172.28.0.12 as source for IPv4\n","2026-01-30T06:49:39Z INF ICMP proxy will use ::1 in zone lo as source for IPv6\n","2026-01-30T06:49:39Z INF ICMP proxy will use 172.28.0.12 as source for IPv4\n","2026-01-30T06:49:39Z INF ICMP proxy will use ::1 in zone lo as source for IPv6\n","2026-01-30T06:49:39Z INF Starting metrics server on 127.0.0.1:20241/metrics\n","2026-01-30T06:49:39Z INF Tunnel connection curve preferences: [X25519MLKEM768 CurveP256] connIndex=0 event=0 ip=198.41.192.27\n","2026/01/30 06:49:39 failed to sufficiently increase receive buffer size (was: 208 kiB, wanted: 7168 kiB, got: 416 kiB). See https://github.com/quic-go/quic-go/wiki/UDP-Buffer-Sizes for details.\n","2026-01-30T06:49:40Z INF Registered tunnel connection connIndex=0 connection=4de35d71-4659-44f5-91a9-f78296c2b2c7 event=0 ip=198.41.192.27 location=lax05 protocol=quic\n"]}]}]}

import streamlit as st
import pandas as pd
import joblib

st.title("⚡ Electricity Usage Predictor")

# --- Inputs ---
hour = st.number_input("Hour", min_value=0, max_value=23, value=18)
temp = st.number_input("Temperature_C", min_value=-10.0, max_value=60.0, value=30.0)
hum = st.number_input("Humidity_%", min_value=0.0, max_value=100.0, value=65.0)

appliance = st.selectbox("Appliance_Type", ["AC","Fan","Lights","Fridge","Heater","WashingMachine"])
house = st.selectbox("House_Type", ["Apartment","Villa","IndependentHouse"])

occ = st.number_input("Occupants", min_value=0.0, max_value=20.0, value=4.0)
weekend = st.selectbox("Weekend", ["No","Yes"])
solar = st.selectbox("Solar_Panel", ["No","Yes"])

# --- Button style (optional) ---
st.markdown(
    '''
    <style>
    div.stButton > button:first-child { background-color: #FF0000; color: white; }
    </style>
    ''',
    unsafe_allow_html=True
)

if st.button(" Predict"):
    try:
        model = joblib.load("model.pkl")
        model_columns = joblib.load("columns.pkl")  # list of columns used during training

        # IMPORTANT: Use SAME feature names as training
        input_df = pd.DataFrame([{
            "Hour": hour,
            "Temperature_C": temp,
            "Humidity_%": hum,
            "Appliance_Type": appliance,
            "House_Type": house,
            "Occupants": occ,
            "Weekend": weekend,
            "Solar_Panel": solar
        }])

        # One-hot encode ONLY the input row (NOT df)
        encoded = pd.get_dummies(
            input_df,
            columns=["Appliance_Type","House_Type","Weekend","Solar_Panel"],
            drop_first=True,
            dtype=int
        )

        # Align columns to training columns
        encoded = encoded.reindex(columns=model_columns, fill_value=0)

        pred = model.predict(encoded)[0]
        st.success(f"✅ Predicted Electricity Usage (kWh): {pred:.2f}")

    except FileNotFoundError:
        st.error("❌ model.pkl / columns.pkl not found in /content. Upload them or generate them first.")
    except Exception as e:
        st.error(f"❌ Error: {e}")

