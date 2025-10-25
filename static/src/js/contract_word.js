/***
 * Contract Word Generator JavaScript
 * Maneja la generación y descarga de documentos Word para contratos
 */

odoo.define('contract_word.js', function (require) {
    'use strict';

    var core = require('web.core');
    var FormView = require('web.FormView');
    var Dialog = require('web.Dialog');
    var _t = core._t;
    var QWeb = core.qweb;

    /**
     * Controlador principal del wizard de contratos
     */
    var ContractWizard = FormView.extend({
        events: {
            'click .generate_contract': '_onGenerateContract',
            'click .download_contract': '_onDownloadContract',
            'change input[name="honorarios_total"]': '_onHonorariosChange',
            'change input[name="anticipo"]': '_onAnticipoChange',
            'change input[name="pago_final"]': '_onPagoFinalChange',
            'click .calculate_payments': '_onCalculatePayments',
            'click .validate_data': '_onValidateData',
            'submit .contract_form': '_onFormSubmit',
            'change .date_input': '_onDateChange',
            'keyup .word_counter': '_onWordCount'
        },

        init: function (parent, state, params) {
            this._super(parent, state, params);
            this.contract_data = {};
            this.generation_in_progress = false;
            this.document_ready = false;
            this._setupFormValidation();
        },

        start: function () {
            var self = this;
            return this._super().then(function () {
                self._initializeForm();
                self._setupFormValidation();
                self._setupDatePickers();
                self._setupAutoCalculations();
                self._loadContractTemplate();
            });
        },

        /**
         * Inicializar formulario con valores por defecto
         */
        _initializeForm: function () {
            // Establecer fecha de fin por defecto (30 días después)
            var fechaFin = new Date();
            fechaFin.setDate(fechaFin.getDate() + 30);
            
            this.$('input[name="fecha_fin"]').val(fechaFin.toISOString().split('T')[0]);
            
            // Establecer número de contrato por defecto
            this._generateContractNumber();
            
            // Configurar textareas con placeholders
            this._setupTextareas();
        },

        /**
         * Configurar validación del formulario
         */
        _setupFormValidation: function () {
            var self = this;
            
            // Validación en tiempo real
            this.$('input, textarea, select').on('blur change', function () {
                self._validateField($(this));
            });

            // Validación de números de cédula
            this.$('input[name="contratante_ci"]').on('input', function () {
                var ci = $(this).val();
                if (ci.length > 10) {
                    $(this).val(ci.substring(0, 10));
                }
                self._validateCI(ci);
            });

            // Validación de honorarios
            this.$('input[name="honorarios_total"]').on('input', function () {
                self._validateHonorarios();
            });
        },

        /**
         * Configurar date pickers
         */
        _setupDatePickers: function () {
            var self = this;
            
            // Configurar date picker para fecha de inicio
            this.$('input[name="fecha_inicio"]').datepicker({
                dateFormat: 'yy-mm-dd',
                onSelect: function (dateText) {
                    self._calculateEndDate(dateText);
                }
            });

            // Configurar date picker para fecha de fin
            this.$('input[name="fecha_fin"]').datepicker({
                dateFormat: 'yy-mm-dd',
                minDate: '+1d'
            });
        },

        /**
         * Configurar cálculos automáticos
         */
        _setupAutoCalculations: function () {
            var self = this;
            
            // Calcular automáticamente pago final
            this.$('input[name="honorarios_total"], input[name="anticipo"]').on('change', function () {
                self._calculatePaymentFinal();
            });
        },

        /**
         * Cargar plantilla de contrato
         */
        _loadContractTemplate: function () {
            var self = this;
            
            // Cargar contenido de ejemplo en los campos
            this.$('textarea[name="objeto_contrato"]').val(
                'Asesoría en el desarrollo de un artículo académico con extensión de 15 a 20 páginas con normas APA 7ª edición.'
            );
            
            this.$('textarea[name="servicios_contratados"]').val(
                'ASESORÍA EN EL DESARROLLO DE UN ARTÍCULO CON UNA EXTENSIÓN DE 15 A 20 PÁGINAS CON NORMAS APA 7 EDICIÓN Y DE ACUERDO AL MANUAL DE LA UNIVERSIDAD O LA REVISTA, TRABAJO CON MENOS DEL 8% DE PLAGIO, INCLUYE CAPACITACIÓN DEL MISMO, SE REALIZARÁ EL PROCESO DE LA PUBLICACIÓN MÁS NO EL PAGO QUE SE DEBE REALIZAR PARA PUBLICARLO\n\nCORRECCIONES (CONFORME AL ANEXO).\n\nCAPACITACIÓN PREVIA LECTURA.'
            );

            // Especificaciones técnicas por defecto
            this.$('textarea[name="especificaciones"]').val(
                'La asesoría incluye:\n\n' +
                '- Las correcciones hasta la aprobación del tutor del artículo con un máximo de 1 mes a partir de la entrega del último capítulo\n' +
                '- 4 horas de capacitación total del artículo\n' +
                '- Chequeo en el contenido de 5 páginas máximo por capítulo\n' +
                '- Incluye chequeo de 10 diapositivas (solo si se contrató el artículo completo)\n' +
                '- Chequeo de un máximo de 0 páginas del Plan de Artículo (Anteproyecto, o perfil de artículo), si este fuera contratado\n' +
                '- Capacitación previo chequeo y aprobación por parte del Administrador y Asesor, que pruebe que el cliente leyó el documento\n' +
                '- Se trabajará en base al formato entregado por el cliente, si se cambia este formato, se generará un valor adicional que debe cancelar el cliente\n' +
                '- La fecha de terminación de la asesoría del documento es según contrato\n' +
                '- El contenido de la asesoría comprende: según objeto del contrato\n' +
                '- La revisión de los contenidos se hará en formato digital, la empresa no imprime documentos\n' +
                '- Una vez coordinadas las horas de capacitación, y si el cliente no asiste, se asumirá como capacitaciones dadas\n' +
                '- Se sugiere que la capacitación sea por capítulo\n' +
                '- La estructura inicial del documento acordada entre el cliente y la empresa no puede ser cambiada, en el caso de hacerlo, tiene costo adicional\n' +
                '- El formato del documento digital es en Microsoft WORD, versión 2010\n' +
                '- El Cliente hace las veces de Tutor, es decir debe chequear que el documento este conforme a la estructura, formatos y lo solicitado por el tutor de la Institución donde estudia\n' +
                '- El cliente se compromete a trabajar en equipo, trabajando al menos un 20% en el estudio y análisis constante del documento y sus avances\n' +
                '- La Empresa no certifica el Abstract del documento\n' +
                '- Se trabajaría con bibliotecas o bases de datos pagadas siempre y cuando el cliente nos facilite el acceso de usuario y contraseña\n' +
                '- El contrato de un trabajo parte teórica no implica el desarrollo de modelos matemáticos, cálculos, simulaciones, prototipos, diseños gráficos o cualquier aspecto práctico que no se haya acordado en los servicios de este presente contrato\n' +
                '- Cualquier información que se haya enviado incompleta o fuera de tiempo, y por ende derive a que el avance o trabajo final se retrase o no se complete, el contratado no asume ninguna responsabilidad\n' +
                '- La empresa no se responsabiliza por los capítulos que no hayan sido contratados o desarrollados por la misma ya sea en contenido, plagio o Inteligencia artificial\n\n' +
                'Nota: SE TRABAJARÁ CON BIBLIOGRAFÍA ACTUALIZADA DE LOS ÚLTIMOS 5 AÑOS CON FUENTES CONFIABLES Y DE LIBRE ACCESO\n\n' +
                'REUNIONES MEDIANTE ZOOM\n' +
                'AVANCES SEMANALES Y CON PREVIA COORDINACIÓN\n' +
                'SE ASUME EL PROCESO DE LA PUBLICACIÓN Y CORRECCIONES, EL PAGO DE LA MISMA PUBLICACIÓN CORRE POR CUENTA DEL CLIENTE'
            );
        },

        /**
         * Validar un campo específico
         */
        _validateField: function ($field) {
            var value = $field.val().trim();
            var fieldName = $field.attr('name');
            var isValid = true;
            var errorMessage = '';

            // Limpiar errores previos
            $field.removeClass('is-invalid');
            $field.siblings('.invalid-feedback').remove();

            switch (fieldName) {
                case 'contratante_name':
                    if (value.length < 3) {
                        isValid = false;
                        errorMessage = 'El nombre debe tener al menos 3 caracteres';
                    }
                    break;
                    
                case 'contratante_ci':
                    if (!/^\d{10}$/.test(value)) {
                        isValid = false;
                        errorMessage = 'La cédula debe tener exactamente 10 dígitos';
                    }
                    break;
                    
                case 'objeto_contrato':
                    if (value.length < 10) {
                        isValid = false;
                        errorMessage = 'El objeto del contrato debe ser más detallado';
                    }
                    break;
                    
                case 'honorarios_total':
                    if (parseFloat(value) <= 0) {
                        isValid = false;
                        errorMessage = 'Los honorarios deben ser mayores a 0';
                    }
                    break;
                    
                case 'fecha_inicio':
                case 'fecha_fin':
                    if (!value) {
                        isValid = false;
                        errorMessage = 'La fecha es obligatoria';
                    }
                    break;
            }

            if (!isValid) {
                $field.addClass('is-invalid');
                $field.after(`<div class="invalid-feedback">${errorMessage}</div>`);
            }

            return isValid;
        },

        /**
         * Validar cédula de identidad
         */
        _validateCI: function (ci) {
            if (ci.length === 10) {
                // Validación básica de cédula ecuatoriana
                var digits = ci.split('').map(Number);
                var province = parseInt(ci.substring(0, 2));
                
                if (province >= 1 && province <= 24) {
                    var checkDigit = digits[9];
                    var sum = 0;
                    
                    for (var i = 0; i < 9; i++) {
                        var digit = digits[i];
                        if (i % 2 === 0) {
                            digit *= 2;
                            if (digit > 9) digit -= 9;
                        }
                        sum += digit;
                    }
                    
                    var calculatedCheck = (10 - (sum % 10)) % 10;
                    
                    if (checkDigit === calculatedCheck) {
                        this.$('input[name="contratante_ci"]').removeClass('is-invalid');
                        this.$('input[name="contratante_ci"]').siblings('.invalid-feedback').remove();
                        return true;
                    }
                }
            }
            
            return false;
        },

        /**
         * Generar número de contrato automáticamente
         */
        _generateContractNumber: function () {
            var now = new Date();
            var contractNumber = now.getFullYear().toString() + 
                               (now.getMonth() + 1).toString().padStart(2, '0') + 
                               now.getDate().toString().padStart(2, '0') + 
                               Math.floor(Math.random() * 1000).toString().padStart(3, '0');
                               
            this.$('input[name="numero_contrato"]').val(contractNumber);
        },

        /**
         * Manejar cambio en honorarios totales
         */
        _onHonorariosChange: function (event) {
            var honorarios = parseFloat(event.target.value) || 0;
            var anticipo = parseFloat(this.$('input[name="anticipo"]').val()) || 0;
            
            // Calcular pago final automáticamente
            var pagoFinal = Math.max(0, honorarios - anticipo);
            this.$('input[name="pago_final"]').val(pagoFinal.toFixed(2));
            
            // Actualizar desglose visual
            this._updatePaymentBreakdown(honorarios, anticipo, pagoFinal);
        },

        /**
         * Manejar cambio en anticipo
         */
        _onAnticipoChange: function (event) {
            var anticipo = parseFloat(event.target.value) || 0;
            var honorarios = parseFloat(this.$('input[name="honorarios_total"]').val()) || 0;
            
            // Validar que el anticipo no sea mayor a los honorarios
            if (anticipo > honorarios) {
                anticipo = honorarios;
                this.$('input[name="anticipo"]').val(honorarios.toFixed(2));
            }
            
            // Calcular pago final
            var pagoFinal = honorarios - anticipo;
            this.$('input[name="pago_final"]').val(pagoFinal.toFixed(2));
            
            // Actualizar desglose visual
            this._updatePaymentBreakdown(honorarios, anticipo, pagoFinal);
        },

        /**
         * Manejar cambio en pago final
         */
        _onPagoFinalChange: function (event) {
            var pagoFinal = parseFloat(event.target.value) || 0;
            var honorarios = parseFloat(this.$('input[name="honorarios_total"]').val()) || 0;
            
            // Calcular anticipo automáticamente
            var anticipo = Math.max(0, honorarios - pagoFinal);
            this.$('input[name="anticipo"]').val(anticipo.toFixed(2));
            
            // Actualizar desglose visual
            this._updatePaymentBreakdown(honorarios, anticipo, pagoFinal);
        },

        /**
         * Actualizar desglose visual de pagos
         */
        _updatePaymentBreakdown: function (honorarios, anticipo, pagoFinal) {
            var $breakdown = this.$('.payment_breakdown');
            
            if ($breakdown.length === 0) {
                // Crear desglose si no existe
                var breakdownHtml = `
                    <div class="payment_breakdown mt-3 p-3 bg-light rounded">
                        <h6>Desglose de Pagos:</h6>
                        <div class="row">
                            <div class="col-md-4">
                                <strong>Total:</strong> $${honorarios.toFixed(2)}
                            </div>
                            <div class="col-md-4">
                                <strong>Anticipo:</strong> $${anticipo.toFixed(2)}
                            </div>
                            <div class="col-md-4">
                                <strong>Pago Final:</strong> $${pagoFinal.toFixed(2)}
                            </div>
                        </div>
                        <div class="progress mt-2" style="height: 20px;">
                            <div class="progress-bar bg-primary" role="progressbar" 
                                 style="width: ${honorarios > 0 ? (anticipo / honorarios * 100) : 0}%">
                                Anticipo: ${honorarios > 0 ? (anticipo / honorarios * 100).toFixed(1) : 0}%
                            </div>
                            <div class="progress-bar bg-success" role="progressbar" 
                                 style="width: ${honorarios > 0 ? (pagoFinal / honorarios * 100) : 0}%">
                                Final: ${honorarios > 0 ? (pagoFinal / honorarios * 100).toFixed(1) : 0}%
                            </div>
                        </div>
                    </div>
                `;
                this.$('.financial_section').after(breakdownHtml);
            } else {
                // Actualizar desglose existente
                $breakdown.find('.col-md-4:eq(0) strong').text(`Total: $${honorarios.toFixed(2)}`);
                $breakdown.find('.col-md-4:eq(1) strong').text(`Anticipo: $${anticipo.toFixed(2)}`);
                $breakdown.find('.col-md-4:eq(2) strong').text(`Pago Final: $${pagoFinal.toFixed(2)}`);
                
                var anticipoPercent = honorarios > 0 ? (anticipo / honorarios * 100) : 0;
                var pagoFinalPercent = honorarios > 0 ? (pagoFinal / honorarios * 100) : 0;
                
                $breakdown.find('.progress-bar:eq(0)')
                    .css('width', anticipoPercent + '%')
                    .text(`Anticipo: ${anticipoPercent.toFixed(1)}%`);
                    
                $breakdown.find('.progress-bar:eq(1)')
                    .css('width', pagoFinalPercent + '%')
                    .text(`Final: ${pagoFinalPercent.toFixed(1)}%`);
            }
        },

        /**
         * Calcular fechas automáticamente
         */
        _calculateEndDate: function (startDate) {
            var start = new Date(startDate);
            var end = new Date(start);
            end.setDate(end.getDate() + 30); // 30 días por defecto
            
            this.$('input[name="fecha_fin"]').val(end.toISOString().split('T')[0]);
        },

        /**
         * Manejar cambio de fecha
         */
        _onDateChange: function (event) {
            var $field = $(event.target);
            var dateValue = $field.val();
            var fieldName = $field.attr('name');
            
            if (fieldName === 'fecha_inicio' && dateValue) {
                this._calculateEndDate(dateValue);
            }
            
            // Validar que fecha fin sea posterior a fecha inicio
            if (fieldName === 'fecha_fin' && dateValue) {
                var fechaInicio = this.$('input[name="fecha_inicio"]').val();
                if (fechaInicio && new Date(dateValue) <= new Date(fechaInicio)) {
                    this._showNotification('La fecha de fin debe ser posterior a la fecha de inicio', 'warning');
                }
            }
        },

        /**
         * Contador de palabras para textareas
         */
        _onWordCount: function (event) {
            var $textarea = $(event.target);
            var text = $textarea.val();
            var words = text.trim().split(/\s+/).filter(word => word.length > 0);
            var wordCount = words.length;
            
            // Mostrar contador
            var $counter = $textarea.siblings('.word_counter');
            if ($counter.length === 0) {
                $counter = $(`<div class="word_counter text-muted small">Palabras: ${wordCount}</div>`);
                $textarea.after($counter);
            }
            $counter.text(`Palabras: ${wordCount}`);
        },

        /**
         * Configurar textareas
         */
        _setupTextareas: function () {
            this.$('textarea').each(function () {
                var $textarea = $(this);
                var $counter = $('<div class="word_counter text-muted small">Palabras: 0</div>');
                $textarea.after($counter);
            });
        },

        /**
         * Validar todos los datos del formulario
         */
        _onValidateData: function (event) {
            event.preventDefault();
            
            var isValid = true;
            var errors = [];
            
            // Validar todos los campos requeridos
            this.$('input[required], textarea[required]').each(function () {
                var $field = $(this);
                if (!$field.val().trim()) {
                    isValid = false;
                    errors.push(`El campo "${$field.attr('name')}" es obligatorio`);
                    $field.addClass('is-invalid');
                } else {
                    $field.removeClass('is-invalid');
                }
            });
            
            // Validaciones específicas
            var ci = this.$('input[name="contratante_ci"]').val();
            if (ci && !this._validateCI(ci)) {
                isValid = false;
                errors.push('La cédula de identidad no es válida');
            }
            
            var honorarios = parseFloat(this.$('input[name="honorarios_total"]').val());
            var anticipo = parseFloat(this.$('input[name="anticipo"]').val());
            var pagoFinal = parseFloat(this.$('input[name="pago_final"]').val());
            
            if (honorarios !== (anticipo + pagoFinal)) {
                isValid = false;
                errors.push('La suma de anticipo y pago final debe ser igual a los honorarios totales');
            }
            
            if (isValid) {
                this._showNotification('Todos los datos son válidos', 'success');
            } else {
                this._showNotification('Errores encontrados:\n' + errors.join('\n'), 'error');
            }
            
            return isValid;
        },

        /**
         * Generar contrato
         */
        _onGenerateContract: function (event) {
            event.preventDefault();
            
            if (this.generation_in_progress) {
                return;
            }
            
            // Validar datos antes de generar
            if (!this._onValidateData(event)) {
                return;
            }
            
            this.generation_in_progress = true;
            this._showLoading('Generando documento Word...');
            
            var self = this;
            var formData = this._getFormData();
            
            // Enviar datos al servidor
            this._rpc({
                model: 'contract.wizard',
                method: 'generate_contract_docx',
                args: [formData]
            }).then(function (result) {
                self.generation_in_progress = false;
                self._hideLoading();
                
                if (result) {
                    self.document_ready = true;
                    self._showNotification('Documento generado exitosamente', 'success');
                    
                    // Habilitar botón de descarga
                    self.$('.download_contract').prop('disabled', false);
                    
                    // Auto-descargar
                    setTimeout(function () {
                        self._onDownloadContract();
                    }, 1000);
                } else {
                    self._showNotification('Error al generar el documento', 'error');
                }
            }).catch(function (error) {
                self.generation_in_progress = false;
                self._hideLoading();
                self._showNotification('Error: ' + error.message, 'error');
            });
        },

        /**
         * Descargar contrato generado
         */
        _onDownloadContract: function (event) {
            if (event) {
                event.preventDefault();
            }
            
            if (!this.document_ready) {
                this._showNotification('Debe generar el documento primero', 'warning');
                return;
            }
            
            // Crear enlace de descarga
            var downloadUrl = '/web/content/?model=contract.wizard&id=' + 
                             this.model.get(this.model.getResId()).id + 
                             '&field=documento_word&filename_field=nombre_archivo&download=true';
                             
            window.open(downloadUrl, '_blank');
            
            this._showNotification('Descarga iniciada', 'success');
        },

        /**
         * Obtener datos del formulario
         */
        _getFormData: function () {
            return {
                'contratante_name': this.$('input[name="contratante_name"]').val(),
                'contratante_ci': this.$('input[name="contratante_ci"]').val(),
                'numero_contrato': this.$('input[name="numero_contrato"]').val(),
                'objeto_contrato': this.$('textarea[name="objeto_contrato"]').val(),
                'servicios_contratados': this.$('textarea[name="servicios_contratados"]').val(),
                'honorarios_total': parseFloat(this.$('input[name="honorarios_total"]').val()),
                'anticipo': parseFloat(this.$('input[name="anticipo"]').val()),
                'pago_final': parseFloat(this.$('input[name="pago_final"]').val()),
                'fecha_inicio': this.$('input[name="fecha_inicio"]').val(),
                'fecha_fin': this.$('input[name="fecha_fin"]').val(),
                'especificaciones': this.$('textarea[name="especificaciones"]').val()
            };
        },

        /**
         * Mostrar notificación
         */
        _showNotification: function (message, type) {
            var alertClass = 'alert-info';
            switch (type) {
                case 'success':
                    alertClass = 'alert-success';
                    break;
                case 'warning':
                    alertClass = 'alert-warning';
                    break;
                case 'error':
                    alertClass = 'alert-danger';
                    break;
            }
            
            var notification = $(`
                <div class="alert ${alertClass} alert-dismissible fade show" role="alert">
                    ${message}
                    <button type="button" class="close" data-dismiss="alert">
                        <span>&times;</span>
                    </button>
                </div>
            `);
            
            this.$('.main-content').prepend(notification);
            
            // Auto-ocultar después de 5 segundos
            setTimeout(function () {
                notification.alert('close');
            }, 5000);
        },

        /**
         * Mostrar pantalla de carga
         */
        _showLoading: function (message) {
            if (this.$loading) {
                this.$loading.remove();
            }
            
            this.$loading = $(`
                <div class="loading-overlay">
                    <div class="loading-content">
                        <div class="spinner-border text-primary" role="status">
                            <span class="sr-only">Cargando...</span>
                        </div>
                        <p class="mt-2">${message}</p>
                    </div>
                </div>
            `);
            
            this.$el.append(this.$loading);
        },

        /**
         * Ocultar pantalla de carga
         */
        _hideLoading: function () {
            if (this.$loading) {
                this.$loading.remove();
                this.$loading = null;
            }
        },

        /**
         * Manejar envío del formulario
         */
        _onFormSubmit: function (event) {
            event.preventDefault();
            this._onGenerateContract(event);
        }
    });

    // Registrar la vista
    core.view_registry.add('contract_wizard', ContractWizard);

    return ContractWizard;
});