$env:JAVA_HOME = "C:\Program Files\Eclipse Adoptium\jdk-17.0.21.10002-hotspot"
$env:Path = "$env:JAVA_HOME\bin;$env:Path"
$env:PYSPARK_PYTHON = (Resolve-Path "$PSScriptRoot\.venv\Scripts\python.exe").Path
$env:PYSPARK_DRIVER_PYTHON = $env:PYSPARK_PYTHON
$env:SPARK_LOCAL_IP = "127.0.0.1"
& "$PSScriptRoot\.venv\Scripts\Activate.ps1"
Write-Host "Entorno listo: Java 17 + PySpark" -ForegroundColor Green
