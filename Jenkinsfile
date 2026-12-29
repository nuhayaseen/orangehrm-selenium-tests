pipeline {
    agent any
    options {
        disableConcurrentBuilds()
    }
    triggers {
        pollSCM('H/5 * * * *')
        cron('H 9 * * *')
    }
    environment {
        PYTHON = 'C:\\Users\\GLOBAL TRADINGS\\AppData\\Local\\Programs\\Python\\Python314\\python.exe'
        HEADLESS = 'true'
    }
    stages {
        stage('Install dependencies') {
            steps {
                bat '"%PYTHON%" -m venv .venv'
                bat '.venv\\Scripts\\python -m pip install -r requirements.txt'
            }
        }
        stage('Run Selenium tests') {
            steps {
                bat 'if exist reports rmdir /s /q reports'
                bat '.venv\\Scripts\\python -m pytest test_orangehrm_login_dashboard.py -v --junitxml=reports/results.xml --html=reports/report.html --self-contained-html'
            }
        }
    }
    post {
        always {
            junit 'reports/results.xml'
            publishHTML([reportDir: 'reports', reportFiles: 'report.html', reportName: 'Pytest HTML Report', keepAll: true, alwaysLinkToLastBuild: true, allowMissing: false])
        }
    }
}// trigger test
