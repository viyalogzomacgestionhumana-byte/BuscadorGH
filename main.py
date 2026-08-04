name: Compilador APK Buscador GH

on:
  push:
    branches: [ main, master ]
  workflow_dispatch:

jobs:
  build:
    runs-on: ubuntu-22.04

    steps:
      - name: 1. Descargar el código
        uses: actions/checkout@v4

      - name: 2. Configurar Python 3.11
        uses: actions/setup-python@v5
        with:
          python-version: '3.11'

      - name: 3. Instalar motor de Android y Linux
        run: |
          sudo apt-get update
          sudo apt-get install -y git zip unzip openjdk-17-jdk autoconf libtool pkg-config zlib1g-dev libncurses5-dev libncursesw5-dev libtinfo5 cmake libffi-dev libssl-dev
          
          # ESTE ES EL CANDADO: Obligamos a todo el sistema a usar versiones estables
          echo "pip<24.1" > /tmp/constraints.txt
          echo "setuptools<70.0.0" >> /tmp/constraints.txt
          echo "PIP_CONSTRAINT=/tmp/constraints.txt" >> $GITHUB_ENV
          
          # Instalamos Buildozer bajo nuestras propias reglas
          pip install buildozer cython virtualenv

      - name: 4. Compilar el APK
        run: yes | buildozer -v android debug

      - name: 5. Entregar el APK terminado
        uses: actions/upload-artifact@v4
        with:
          name: BuscadorGH_APK
          path: bin/*.apk
