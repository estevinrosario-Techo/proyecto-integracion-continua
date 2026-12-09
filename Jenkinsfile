pipeline {
    agent any

    options {
        timestamps()
        disableConcurrentBuilds()
        buildDiscarder(logRotator(numToKeepStr: '15'))
    }

    triggers {
        // Consulta GitHub cada 5 minutos (no se usa webhook porque Jenkins es local)
        pollSCM('H/5 * * * *')
    }

    environment {
        // Nombre de proyecto fijo para que Compose no choque con otras ejecuciones
        COMPOSE_PROJECT_NAME = 'ic-jenkins'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'git log -1 --oneline'
            }
        }

        stage('Pruebas unitarias') {
            steps {
                // La etapa "test" del Dockerfile ejecuta pytest; si falla, el build falla
                sh 'docker build --target test -t ic-api-test ./api'
                sh 'docker build --target test -t ic-web-test ./web'
            }
        }

        stage('Build') {
            steps {
                sh 'docker compose build'
            }
        }

        stage('Deploy') {
            steps {
                // --wait espera a que los healthchecks de api y web estén en "healthy"
                sh 'docker compose up -d --wait'
                sh 'docker compose ps'
            }
        }

        stage('Prueba de integracion') {
            steps {
                sh 'bash scripts/prueba_integracion.sh'
            }
        }
    }

    post {
        always {
            sh 'docker compose logs --no-color > compose.log || true'
            archiveArtifacts artifacts: 'compose.log', allowEmptyArchive: true
            sh 'docker compose down --volumes --remove-orphans || true'
        }
        success {
            echo 'Pipeline completado: las dos imagenes se construyeron, se desplegaron y se comunican.'
        }
        failure {
            echo 'Pipeline fallido: revise la etapa en rojo y el archivo compose.log.'
        }
    }
}
