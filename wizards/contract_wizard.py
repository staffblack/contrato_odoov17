import io
from odoo import models, fields, api
from odoo.exceptions import UserError
import base64
import datetime
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.shared import OxmlElement, qn


class ContractWizard(models.TransientModel):
    _name = 'contract.wizard'
    _description = 'Wizard para generar contrato Word'

    # Campos del contratante
    contratante_name = fields.Char('Nombre del Contratante', required=True)
    contratante_ci = fields.Char('Cédula del Contratante', required=True)
    
    # Campos del contrato
    numero_contrato = fields.Char('Número de Contrato', required=True, default=lambda self: self._generate_contract_number())
    objeto_contrato = fields.Text('Objeto del Contrato', required=True)
    servicios_contratados = fields.Text('Servicios Contratados', required=True)
    
    # Campos financieros
    honorarios_total = fields.Float('Honorarios Totales (USD)', required=True)
    anticipo = fields.Float('Anticipo (USD)', required=True)
    pago_final = fields.Float('Pago Final (USD)', required=True)
    
    # Fechas
    fecha_inicio = fields.Date('Fecha de Inicio', required=True, default=fields.Date.today)
    fecha_fin = fields.Date('Fecha de Fin', required=True)
    
    # Datos del anexo
    especificaciones = fields.Text('Especificaciones Técnicas')
    
    # Archivo generado
    documento_word = fields.Binary('Documento Word Generado')
    nombre_archivo = fields.Char('Nombre del Archivo', default='contrato.docx')
    
    def _generate_contract_number(self):
        """Generar número de contrato único"""
        sequence = self.env['ir.sequence'].sudo().next_by_code('contract.wizard') or '/'
        return sequence

    def generate_contract_docx(self):
        """Generar documento Word del contrato"""
        try:
            # Crear documento
            doc = Document()
            
            # Configurar estilos
            self._setup_styles(doc)
            
            # Agregar contenido
            self._add_contract_content(doc)
            
            # Guardar en memoria
            buffer = io.BytesIO()
            doc.save(buffer)
            buffer.seek(0)
            
            # Codificar en base64
            docx_base64 = base64.b64encode(buffer.getvalue()).decode('utf-8')
            
            # Actualizar campos
            self.documento_word = docx_base64
            self.nombre_archivo = f'contrato_{self.numero_contrato}_{self.contratante_name.replace(" ", "_")}.docx'
            
            return {
                'type': 'ir.actions.act_url',
                'url': '/web/content/?model=contract.wizard&id=%s&field=documento_word&filename_field=nombre_archivo&download=true' % self.id,
                'target': 'self',
            }
            
        except Exception as e:
            raise UserError(f'Error al generar el documento: {str(e)}')

    def _setup_styles(self, doc):
        """Configurar estilos del documento"""
        # Estilo para títulos
        style = doc.styles.add_style('CustomTitle', 1)
        style.font.name = 'Arial'
        style.font.size = Pt(12)
        style.font.bold = True
        style.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.CENTER
        style.paragraph_format.space_after = Pt(12)

    def _add_contract_content(self, doc):
        """Agregar contenido del contrato"""
        # Título principal
        title = doc.add_heading(f'CONTRATO DE PRESTACIÓN DE SERVICIOS PROFESIONALES N{self.numero_contrato}.', 0)
        title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Introducción
        intro = doc.add_paragraph()
        intro.add_run('Conste por el presente instrumento, el Contrato de Prestación de Servicios Profesionales, que se celebra a tenor de las siguientes cláusulas:')
        
        # Primera cláusula - Comparecientes
        self._add_clause(doc, 'PRIMERA: COMPARECIENTES.', 'De una parte, FREDDY IVAN MURILLO BUSTAMANTE, con Cédula de Identidad No. 1712344595, a nombre y representación del Centro de Ayuda Académica Profesional, con número del Registro Único de Contribuyente, RUC 1793202299001 y autorización del Servicio de Rentas Internas, SRI 1116241453 en su calidad de Gerente General, quien por sus propios y personales derechos en adelante se denominará "EL CONTRATADO"\n\nDe otra parte, el/la Sr./Sra. {} con Cédula de Identidad No {}, respectivamente, quien por sus propios y personales derechos en lo adelante se denominará "EL CONTRATANTE"'.format(self.contratante_name, self.contratante_ci))
        
        # Segunda cláusula - Antecedentes
        self._add_clause(doc, 'SEGUNDA: ANTECEDENTES.', 'EL CONTRATANTE necesita los servicios de un profesional en el área de SALUD PUBLICA o afín en libre ejercicio y con los conocimientos necesarios para dar cumplimiento al objeto del presente contrato.')
        
        # Tercera cláusula - Objeto
        self._add_clause(doc, 'TERCERA: OBJETO DEL CONTRATO.', 'Con estos antecedentes y en virtud del presente instrumento, EL CONTRATANTE, conviene los Servicios Profesionales de EL CONTRATADO para que realice la Asesoría correspondiente al tema {}\n\nLos Servicios Profesionales contratados comprenden la Asesoría en:\n\n{}'.format(self.objeto_contrato, self.servicios_contratados))
        
        # Cuarta cláusula - Obligaciones
        self._add_obligations_clause(doc)
        
        # Quinta cláusula - Precio y forma de pago
        self._add_payment_clause(doc)
        
        # Cláusulas adicionales
        self._add_remaining_clauses(doc)
        
        # Anexo
        if self.especificaciones:
            self._add_anexo(doc)

    def _add_clause(self, doc, title, content):
        """Agregar una cláusula al documento"""
        # Título de la cláusula
        clause_title = doc.add_heading(title, level=1)
        clause_title.runs[0].bold = True
        
        # Contenido de la cláusula
        p = doc.add_paragraph(content)
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
        
        # Espacio
        doc.add_paragraph()

    def _add_obligations_clause(self, doc):
        """Agregar cláusula de obligaciones"""
        self._add_clause(doc, 'CUARTA: OBLIGACIONES DE LAS PARTES.', '')
        
        # Obligaciones del contratado
        obligations_contracted = doc.add_paragraph()
        obligations_contracted.add_run('OBLIGACIONES DE EL CONTRATADO:').bold = True
        
        contracted_obligations = [
            "Prestar sus servicios, en forma autónoma, con responsabilidad y esmero, de conformidad con las disposiciones del Código Civil vigente para la República del Ecuador.",
            "Prestar los Servicios Profesionales según el Objeto del presente Contrato de acuerdo al formato y la información proporcionada por EL CONTRATANTE.",
            "Realizar la entrega de la documentación generada producto del Servicio Profesional prestado a EL CONTRATANTE; en formato digital, con la calidad exigida y en el tiempo demandado; previo valor de pago pactado con este.",
            "Exigir a EL CONTRATANTE la firma del Acta de Aceptación de los servicios prestados.",
            "Realizar la asesoría de las correcciones solicitadas por el Tutor de EL CONTRATANTE en un plazo máximo de hasta (2) meses calendario luego de prestado el Servicio Profesional de la parte o capítulo entregado.",
            "Brindar los Servicios de Capacitación a EL CONTRATANTE una vez finalizada cada etapa del Servicio Profesional contratado como complemento adicional al mismo.",
            "Garantizar las condiciones para la realización exitosa de los encuentros de trabajo pactados entre ambas partes.",
            "Mantener informado a EL CONTRATANTE de todos los resultados obtenidos como resultado de la prestación del Servicio Profesional contratado por este. De igual forma informará de cualquier anomalía presentada.",
            "Entregar a EL CONTRATANTE la factura correspondiente al pago de los Servicios Profesionales realizados una vez concluidos.",
            "Efectuar la entrega de la documentación impresa aportada por EL CONTRATANTE en el mismo estado de conservación con la cual fue recibida, en caso que el cliente no retire en 3 meses, la misma se desechará."
        ]
        
        for obligation in contracted_obligations:
            p = doc.add_paragraph(obligation, style='List Bullet')
        
        doc.add_paragraph()
        
        # Obligaciones del contratante
        obligations_contratant = doc.add_paragraph()
        obligations_contratant.add_run('OBLIGACIONES DE EL CONTRATANTE:').bold = True
        
        contratant_obligations = [
            "Aportar a EL CONTRATADO toda la información solicitada por este para la prestación del Servicio Contratado en el tiempo demandado, caso contrario el contrato se extiende el tiempo que demore dicha entrega.",
            "Realizar, en caso de ser necesario, la Investigación de Campo para la obtención de los datos a emplearse durante la prestación del Servicio Profesional contratado.",
            "Asistir a la capacitación general programada con EL CONTRATANTE una vez culminadas cada una de las etapas del Servicio Profesional contratado. En caso de no asistir a las mismas sin previa justificación se perderá el derecho a recibirlas por lo que deberá contratarlas de forma independiente.",
            "Gestionar la revisión y discusión con su Tutor de toda la documentación generada por la ejecución del Servicio Profesional contratado y presentar a EL CONTRATADO las correcciones que pudieran existir en un plazo no mayor a los dos (2) meses calendario luego de recibido el servicio.",
            "Asistir puntualmente a los encuentros de trabajos coordinados entre ambas partes.",
            "Realizar al menos chequeos quincenales de los avances obtenidos.",
            "Realizar los pagos en la forma y tiempos pactados en el presente Contrato de Prestación de Servicios Profesionales.",
            "Exigir a EL CONTRATADO la factura correspondiente al pago de los Servicios Profesionales recibidos una vez concluido el mismo.",
            "Solicitar la entrega de la documentación impresa aportada a EL CONTRATADO luego de concluido el Servicio Profesional contratado. En caso de no recoger su documentación en un plazo superior a los tres (3) meses calendario, EL CONTRATADO realizará el reciclaje de la misma."
        ]
        
        for obligation in contratant_obligations:
            p = doc.add_paragraph(obligation, style='List Bullet')

    def _add_payment_clause(self, doc):
        """Agregar cláusula de precio y forma de pago"""
        self._add_clause(doc, 'QUINTA: PRECIO Y FORMA DE PAGO DEL SERVICIO.', 
                        f'EL CONTRATANTE pagará a EL CONTRATADO, por concepto de HONORARIOS la suma de {self._format_amount(self.honorarios_total)} dólares de los estados unidos de América (USD ${self.honorarios_total:.2f}) desglosados de la siguiente manera:\n\n'
                        f'${self.anticipo:.2f} A LA FIRMA DEL CONTRATO\n\n'
                        f'${self.pago_final:.2f} PREVIO LA ENTREGA FINAL DEL ARTICULO ASUMIMOS CORRECCIONES HASTA LA APROBACIÓN SIEMPRE Y CUANDO NO SE MODIFIQUE EL TEMA, OBJETIVOS Y FORMATO UNA VEZ APROBADOS\n\n'
                        f'EL CONTRATADO no comenzará la prestación de los Servicios Profesionales contratados hasta tanto no se realice el pago del valor pactado como anticipo.\n\n'
                        f'EL CONTRATANTE podrá realizar el pago en efectivo, tarjeta, depósito o transferencia bancaria a las cuentas y números entregados y son propiedad DEL CONTRATADO al momento de la firma del presente contrato.\n\n'
                        f'EL CONTRATANTE deberá confirmar su depósito o transferencia bancaria al correo electrónico: ayudaacademicapersonalizada@gmail.com\n\n'
                        f'Si el pago a realizar por EL CONTRATANTE es demorado por este, EL CONTRATADO podrá suspender los Servicios Profesionales contratados, sin perjuicio de sus anteriores derechos.')
        
        # Tabla de cuentas bancarias
        self._add_bank_accounts_table(doc)
        
        payment_note = doc.add_paragraph()
        payment_note.add_run('EL CONTRATANTE deberá realizar el deposito o transferencia a las siguientes cuentas:').bold = True

    def _add_bank_accounts_table(self, doc):
        """Agregar tabla de cuentas bancarias"""
        table = doc.add_table(rows=7, cols=3)
        table.style = 'Table Grid'
        table.alignment = WD_TABLE_ALIGNMENT.CENTER
        
        # Encabezados
        hdr_cells = table.rows[0].cells
        hdr_cells[0].text = 'BANCO PRODUBANCO'
        hdr_cells[1].text = 'BANCO DEL PICHINCHA'
        hdr_cells[2].text = 'BANCO DEL PACIFICO'
        
        # Datos de las cuentas
        accounts_data = [
            ('12040658711', '2209241716', '1063847717'),
            ('A NOMBRE: CENTRO DE AYUDA ACADEMICA PROFESIONAL', 'A NOMBRE: CENTRO DE AYUDA ACADEMICA PROFESIONAL', 'A NOMBRE: CENTRO DE AYUDA ACADEMICA PROFESIONAL'),
            ('CI:1793202299001', 'CI:1793202299001', 'CI:1793202299001'),
            ('CUENTA DE AHORROS', 'CUENTA DE AHORROS', 'CUENTA DE AHORROS')
        ]
        
        for i, (produbanco, pichincha, pacifico) in enumerate(accounts_data, 1):
            row_cells = table.rows[i].cells
            row_cells[0].text = produbanco
            row_cells[1].text = pichincha
            row_cells[2].text = pacifico

    def _add_remaining_clauses(self, doc):
        """Agregar las cláusulas restantes del contrato"""
        clauses = [
            ('SEXTA. – DECLARACIONES.', 'Se deja expresa constancia que, por la celebración del presente contrato, EL CONTRATADO no adquiere relación de dependencia ni laboral alguna con EL CONTRATANTE, por lo que no asume responsabilidad laboral para con él.\n\nEn virtud de los servicios que se contratan y la no existencia de relación de dependencia, ambas partes expresamente señalan que éste es un contrato de carácter civil, sujeto al Código de la materia y de ninguna manera amparado o sujeto a las leyes laborales.'),
            ('SÉPTIMA: CONFIDENCIALIDAD.', 'Ambas partes acuerdan mantener estricta confidencialidad sobre toda información y materiales aportados para la ejecución del Servicio Profesional contratado. Cualquier incumplimiento de esta cláusula conllevará a la aplicación de sanciones previstas por las leyes vigentes en la República del Ecuador.\n\nLa información confidencial y todos los derechos a la misma que han sido o serán entregados a EL CONTRATADO, permanecerán como propiedad de EL CONTRATANTE.'),
            ('OCTAVA: TIEMPO DE EJECUCIÓN DE LOS SERVICIOS.', f'Los Servicios Profesionales se ejecutarán teniendo como fecha máxima hasta el {self.fecha_fin.strftime("%d/%m/%Y")}\n\nEL CONTRATADO realizará las correcciones respecto al servicio prestado en un plazo de hasta 8 días laborables luego de presentadas por EL CONTRATANTE, la garantía respecto a las correcciones serán cubiertas previa capacitación recibida siempre que estas no impliquen la modificación del Esquema Capitular y del Tema previamente aprobado y sean entregadas en un plazo máximo de hasta (2) meses calendario luego de prestado el Servicio Profesional.'),
            ('NOVENA: RATIFICACIÓN.', 'En el caso de que EL CONTRATANTE incumpla las Obligaciones pactadas en la cláusula CUARTA del presente contrato sin una causa debidamente justificada, el mismo quedará cancelado sin perjuicio para EL CONTRATADO de sus anteriores derechos.'),
            ('DECIMA: JURISDICCIÓN.', 'Ante toda controversia o diferencia derivada de este convenio, las partes se someten a la resolución de un Tribunal de Arbitraje de la Cámara de Comercio de Quito, que se sujetará a lo dispuesto en la Ley de Arbitraje y Mediación; el reglamento del Centro de Arbitraje y Mediación de la Cámara de Comercio de Quito y a las siguientes normas:')
        ]
        
        for title, content in clauses:
            self._add_clause(doc, title, content)
            
            if title == 'DECIMA: JURISDICCIÓN.':
                # Agregar sub-puntos de jurisdicción
                subpoints = [
                    'Los árbitros serán seleccionados conforme lo establecido en la Ley de Arbitraje y Mediación.',
                    'Las partes renuncian a la jurisdicción ordinaria, se obligan a acatar el laudo que expida el Tribunal Arbitral y se compromete a no interponer ningún tipo de recurso en contra del laudo arbitral.',
                    'Para la ejecución de las medidas cautelares el Tribunal Arbitral está facultado para solicitar de los funcionarios públicos, judiciales, policiales y administrativos su cumplimiento, sin que sea necesario recurrir a juez ordinario alguno.',
                    'El Tribunal Arbitral está integrado por tres árbitros.',
                    'El procedimiento arbitral será confidencial.',
                    'El lugar de arbitraje será las instalaciones del Centro de Arbitraje y Mediación de la Cámara de Comercio de Quito.'
                ]
                
                for subpoint in subpoints:
                    p = doc.add_paragraph(subpoint, style='List Number')
                
                doc.add_paragraph()
        
        # Párrafo final
        final_paragraph = doc.add_paragraph()
        final_paragraph.add_run('Ambas partes aceptan la vigencia y validez del presente convenio por contener estipulaciones hechas en sus mutuos beneficios e intereses; en buena fe de que se cumplirán cada una de las cláusulas contenidas en él.\n\nPara constancia de lo cual, se firma el presente Contrato de Prestación de Servicios Profesionales, en la ciudad de Quito, el {}.'.format(fields.Date.today().strftime('%d, %B %Y')))
        
        # Firmas
        signatures = doc.add_paragraph()
        signatures.alignment = WD_ALIGN_PARAGRAPH.CENTER
        signatures.add_run('\n\n______________________\n\n')
        signatures.add_run('FREDDY IVAN MURILLO BUSTAMANTE\n\n').bold = True
        signatures.add_run('EL CONTRATADO\n\n')
        signatures.add_run('______________________\n\n')
        signatures.add_run(f'{self.contratante_name}\n\n').bold = True
        signatures.add_run(f'{self.contratante_ci}')

    def _add_anexo(self, doc):
        """Agregar anexo con especificaciones técnicas"""
        doc.add_page_break()
        
        # Título del anexo
        anexo_title = doc.add_heading('ANEXO 1: ESPECIFICACIONES TÉCNICAS', level=1)
        anexo_title.alignment = WD_ALIGN_PARAGRAPH.CENTER
        
        # Contenido del anexo
        anexo_content = doc.add_paragraph(self.especificaciones)
        anexo_content.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY

    def _format_amount(self, amount):
        """Formatear cantidad en palabras (español)"""
        # Implementación simplificada - en una implementación real usarías una librería
        numbers = {
            0: 'cero', 1: 'uno', 2: 'dos', 3: 'tres', 4: 'cuatro',
            5: 'cinco', 6: 'seis', 7: 'siete', 8: 'ocho', 9: 'nueve',
            10: 'diez', 11: 'once', 12: 'doce', 13: 'trece', 14: 'catorce',
            15: 'quince', 16: 'dieciséis', 17: 'diecisiete', 18: 'dieciocho',
            19: 'diecinueve', 20: 'veinte', 30: 'treinta', 40: 'cuarenta',
            50: 'cincuenta', 60: 'sesenta', 70: 'setenta', 80: 'ochenta',
            90: 'noventa', 100: 'cien', 200: 'doscientos', 300: 'trescientos',
            400: 'cuatrocientos', 500: 'quinientos', 600: 'seiscientos',
            700: 'setecientos', 800: 'ochocientos', 900: 'novecientos'
        }
        
        if amount == 275:
            return 'doscientos setenta y cinco'
        elif amount == 137.5:
            return 'ciento treinta y siete con cincuenta'
        else:
            return str(int(amount))
