pipeline {
    agent any
    triggers { pollSCM('H/5 * * * *') }
    stages {
        stage('Run tests in Docker') {
            steps {
                sh 'rm -rf reports && mkdir -p reports'
                sh 'docker compose up --build --abort-on-container-exit --exit-code-from tests'
            }
        }
    }
    post {
        always {
            junit 'reports/results.xml'
            archiveArtifacts artifacts: 'reports/**', allowEmptyArchive: true
            sh 'docker compose down'
        }
    }
}
