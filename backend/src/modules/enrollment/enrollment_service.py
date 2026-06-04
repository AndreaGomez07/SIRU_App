class EnrollmentService:

    def __init__(self, rules_engine, payment_service):
        # Permite inyectar dependencias.
        self.rules_engine = rules_engine
        self.payment_service = payment_service

    def open_period(self, start_date, end_date):
        """Abre el periodo oficial de matrícula.
        Retorna confirmación o error si ya existe un periodo activo.
        """
        pass

    def enroll_student(self, student_id, subject_id):
        """Matricula un estudiante en una materia.
        Válida los prerrequisitos antes de registrar la matrícula.
        """
        pass

    def close_period(self):
        """Finaliza el periodo de matricula.
        Bloquea nuevas inscripciones.
        """
        pass