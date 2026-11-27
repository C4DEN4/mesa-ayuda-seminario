# Trazabilidad de requisitos a pruebas automatizadas

La especificación vigente 1.3 usa S2 como fuente documental y distingue las citas simuladas del Anexo A de la entrevista con cliente o compañero pendiente en P-01. Esta tabla conecta los criterios del prototipo con pruebas reales del repositorio; las pruebas de software no validan las respuestas ficticias ni sustituyen la entrevista. El resultado de la última ejecución debe consultarse en [evidencias](../evidencias/).

| Historia o RNF | Casos y evidencia ejecutable |
| --- | --- |
| HU-01 registro | [Contrato con normales, límites y errores](../../tests/test_contrato.py); `test_registrar_incidente_y_evento_atomico` y `test_incidente_invalido_no_persiste` en [API](../../tests/test_api.py). |
| HU-02 consulta propia | `test_solicitante_solo_lista_y_ve_sus_incidentes` en [API](../../tests/test_api.py). |
| HU-03 prioridad | `test_flujo_completo_con_trazabilidad_y_cierre` en [API](../../tests/test_api.py); `test_solicitante_no_puede_alterar_prioridad_ni_asignacion` en [seguridad](../../tests/test_security.py). |
| HU-04 asignación | `test_asignacion_rechaza_tecnico_invalido` y `test_no_puede_asignar_solicitante_como_tecnico` en [API](../../tests/test_api.py). |
| HU-05 resolución | `test_resolucion_exige_estado_en_progreso_y_texto_suficiente` y `test_tecnico_asignado_resuelve_pero_solo_coordinador_cierra` en [API](../../tests/test_api.py). |
| HU-06 cierre | `test_flujo_completo_con_trazabilidad_y_cierre` y `test_no_inicia_sin_tecnico_ni_salta_a_cerrado` en [API](../../tests/test_api.py). |
| HU-07 historial | `test_flujo_completo_con_trazabilidad_y_cierre` y `test_solicitante_solo_lista_y_ve_sus_incidentes` en [API](../../tests/test_api.py). |
| HU-08 filtros | `test_filtrar_por_estado_prioridad_y_asunto`, `test_paginacion_estable_sin_duplicados` y `test_filtros_invalidos_generan_400` en [API](../../tests/test_api.py). |
| HU-09 sesión | `test_login_exige_csrf`, `test_sql_injection_en_login_no_autentica` y `test_cabeceras_y_cookie_de_sesion` en [seguridad](../../tests/test_security.py); `test_logout_invalida_sesion` en [web](../../tests/test_web.py). |
| RNF-01 acceso | [Pruebas de roles, IDOR y CSRF](../../tests/test_security.py) y [visibilidad](../../tests/test_api.py). |
| RNF-02 paginación y rendimiento | [Paginación estable](../../tests/test_api.py). El objetivo con 1000 tickets requiere la medición específica indicada en la especificación; una paginación correcta no demuestra por sí sola el tiempo objetivo. |
| RNF-03 consistencia | `test_registrar_incidente_y_evento_atomico` y `test_actualizacion_obsoleta_no_pisa_cambios_ni_crea_eventos` en [API](../../tests/test_api.py). |
| RNF-04 credenciales | `test_hash_scrypt_con_sal_distinta_y_no_se_guarda_password` y `test_login_limita_intentos_por_origen` en [seguridad](../../tests/test_security.py). |
| RNF-05 mantenibilidad | [Pipeline](../../.github/workflows/ci.yml), configuración de Ruff en [pyproject.toml](../../pyproject.toml) y evidencias de instalación limpia cuando estén registradas. |
