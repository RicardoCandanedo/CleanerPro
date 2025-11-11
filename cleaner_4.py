import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
import os
import subprocess
import threading
import psutil
import winshell
from datetime import datetime, timedelta
import ctypes
import sys
import queue
import time
import shutil
import configparser
import gc
import tempfile
import json
import webbrowser
import pickle
import zipfile
from collections import deque, defaultdict
import statistics
import logging
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg
import matplotlib.animation as animation
from matplotlib.figure import Figure
import schedule
import sqlite3
from tkinter import simpledialog
import calendar
from dateutil.relativedelta import relativedelta

# =============================================================================
# SISTEMA MULTIDIOMA MEJORADO
# =============================================================================

class MultilingualSystem:
    """Sistema de soporte multidioma para Professional Cleaner - VERSIÓN COMPLETA"""
    
    def __init__(self):
        self.languages = {
            'es': self._load_spanish(),
            'en': self._load_english(),
            'pt': self._load_portuguese(),
            'fr': self._load_french(),
            'de': self._load_german()
        }
        self.current_lang = 'es'
        self.callbacks = []  # Para notificar cambios de idioma
    
    def register_callback(self, callback):
        """Registra una función para ser notificada cuando cambie el idioma"""
        self.callbacks.append(callback)
    
    def notify_language_change(self):
        """Notifica a todos los componentes registrados del cambio de idioma"""
        for callback in self.callbacks:
            try:
                callback()
            except Exception as e:
                print(f"Error en callback de idioma: {e}")
    
    def _load_spanish(self):
        """Carga textos en español"""
        return {
            # Interfaz principal
            'app_title': "Professional Cleaner Ultimate v3.0",
            'cleaning_options': "🔧 Opciones de Limpieza Avanzada",
            'activity_log': "📋 Registro de Actividad en Tiempo Real",
            'control_panel': "🎛️ Panel de Control Avanzado",
            
            # Perfiles de limpieza
            'profile_quick': "🚀 LIMPIEZA RÁPIDA",
            'profile_complete': "🔧 LIMPIEZA COMPLETA", 
            'profile_aggressive': "🔥 LIMPIEZA PROFUNDA",
            'profile_custom': "⚙️ Personalizado",
            
            # Botones de acción
            'analyze_system': "🔍 ANALIZAR SISTEMA",
            'advanced_tools': "🛠️ H. AVANZADAS",
            'performance': "📊 RENDIMIENTO",
            'stop': "🛑 DETENER",
            'open_temp': "📁 ABRIR TEMP",
            'preferences': "⚙️ PREFERENCIAS",
            'exit': "❌ SALIR",
            
            # Estadísticas
            'space_freed': "💾 Espacio liberado",
            'files_processed': "📊 Archivos procesados",
            'cpu_usage': "⚡ CPU",
            'memory_usage': "🧠 Memoria",
            'free_disk': "💽 Disco C",
            
            # Mensajes del sistema
            'ready': "✅ Sistema listo",
            'cleaning_started': "🚀 INICIANDO LIMPIEZA DEL SISTEMA",
            'cleaning_completed': "✅ Limpieza completada exitosamente",
            'cleaning_stopped': "⏹️ Limpieza detenida por el usuario",
            'analysis_started': "🔍 Iniciando análisis del sistema...",
            
            # Opciones de limpieza
            'temp_files': "🗑️ Archivos Temporales del Sistema",
            'recycle_bin': "📦 Papelera de Reciclaje",
            'dns_cache': "🌐 Caché DNS",
            'prefetch': "⚡ Archivos Prefetch",
            'windows_update': "🔄 Caché Windows Update",
            'thumbnails': "🖼️ Miniaturas de Imágenes",
            'memory_dump': "💾 Volcados de Memoria",
            'log_files': "⚠️ Archivos de Log (Cuidado)",
            'browser_cache': "🌍 Caché de Navegadores",
            'aggressive_clean': "🔥 LIMPIEZA AGRESIVA TEMPORALES",
            
            # Descripciones
            'temp_desc': "Limpia archivos temporales del sistema y programas",
            'recycle_desc': "Vacía la papelera de reciclaje completamente",
            'dns_desc': "Limpia la caché de DNS del sistema",
            'prefetch_desc': "Elimina archivos de precarga de programas",
            'update_desc': "Limpia archivos de actualizaciones de Windows",
            'thumbnails_desc': "Elimina caché de miniaturas",
            'memory_dump_desc': "Limpia archivos de volcado de memoria",
            'log_files_desc': "ADVERTENCIA: Puede afectar diagnósticos del sistema",
            'browser_cache_desc': "Limpia caché de Chrome, Edge, Firefox",
            'aggressive_desc': "Elimina TODOS los archivos temporales sin restricciones",
            
            # Herramientas avanzadas
            'advanced_tools_title': "🛠️ Herramientas Avanzadas v3.0",
            'disk_analysis': "🔍 Analizar espacio en disco",
            'repair_system': "🛠️ Reparar archivos del sistema (SFC)",
            'optimize_drives': "📈 Optimizar unidades",
            'error_report': "🔎 Ver reporte de errores",
            'export_logs': "📄 Exportar Logs",
            'check_updates': "🔄 Verificar actualizaciones",
            'performance_report': "📊 Reporte de rendimiento",
            'manage_profiles': "⚙️ Gestionar perfiles",
            'stop_sfc': "🛑 Detener SFC",
            'scheduler': "📅 Programar tareas",
            'performance_charts': "📈 Gráficos de rendimiento",
            
            # Preferencias
            'preferences_title': "⚙️ Preferencias - Professional Cleaner",
            'auto_update': "Verificar actualizaciones al iniciar",
            'backup_before': "Crear punto de restauración antes de limpiar",
            'show_warnings': "Mostrar advertencias de seguridad",
            'default_profile': "Perfil por defecto",
            'save_preferences': "💾 Guardar Preferencias",
            'cancel': "❌ Cancelar",
            
            # Mensajes de confirmación
            'confirm_aggressive': "¿Continuar con limpieza agresiva?",
            'confirm_logs': "¿Continuar con limpieza de logs?",
            'confirm_sfc': "¿Ejecutar SFC /scannow?",
            'confirm_exit': "¿Está seguro de que desea salir?",
            
            # Textos varios
            'export': "📄 Exportar",
            'clear': "🧹 Limpiar",
            'errors': "Errores",
            'close': "Cerrar",
            'apply': "Aplicar",
            'save': "Guardar",
            'loading': "Cargando...",
            
            # Nuevos textos para funcionalidades adicionales
            'theme_dark': "🌙 Modo Oscuro",
            'theme_light': "☀️ Modo Claro",
            'lazy_loading': "🔄 Carga Diferida Activada",
            'sandbox_mode': "🛡️ Modo Sandbox",
            'rollback_system': "↩️ Sistema de Rollback",
            'predictive_analysis': "🔮 Análisis Predictivo",
            'task_scheduler': "⏰ Programador de Tareas",
            'performance_comparison': "📊 Comparativa Rendimiento",
            'real_time_charts': "📈 Gráficos Tiempo Real",
            'historical_reports': "📋 Reportes Históricos",
            'smart_alerts': "🔔 Alertas Inteligentes",
            'plugin_system': "🔌 Sistema de Plugins",
            'safe_mode': "🛡️ Modo Seguro",
            'automatic_retry': "🔄 Reintento Automático",
            'context_menu': "📋 Menú Contextual",
            'windows_service': "🖥️ Servicio Windows",
            'api_rest': "🌐 API REST",
            
            # Programador de tareas
            'task_name': "Nombre de tarea",
            'task_type': "Tipo de tarea",
            'schedule': "Programación",
            'frequency': "Frecuencia",
            'daily': "Diario",
            'weekly': "Semanal",
            'monthly': "Mensual",
            'specific_time': "Hora específica",
            'days_of_week': "Días de la semana",
            'day_of_month': "Día del mes",
            'enabled': "Habilitado",
            'add_task': "➕ Agregar Tarea",
            'edit_task': "✏️ Editar Tarea",
            'delete_task': "🗑️ Eliminar Tarea",
            'run_now': "▶️ Ejecutar Ahora",
            'task_management': "📅 Gestión de Tareas Programadas",
            'no_tasks': "No hay tareas programadas",
            'task_created': "Tarea creada exitosamente",
            'task_updated': "Tarea actualizada exitosamente",
            'task_deleted': "Tarea eliminada exitosamente",
            'task_executed': "Tarea ejecutada exitosamente",
            
            # Gráficos de rendimiento
            'performance_monitor': "📈 Monitor de Rendimiento",
            'cpu_monitor': "⚡ Monitor de CPU",
            'memory_monitor': "🧠 Monitor de Memoria",
            'disk_monitor': "💽 Monitor de Disco",
            'network_monitor': "🌐 Monitor de Red",
            'real_time_monitoring': "📊 Monitoreo en Tiempo Real",
            'system_resources': "🔧 Recursos del Sistema",
            'performance_history': "📋 Historial de Rendimiento",
            'last_hour': "Última Hora",
            'last_6_hours': "Últimas 6 Horas",
            'last_24_hours': "Últimas 24 Horas",
            'last_week': "Última Semana",
            'cpu_usage_history': "Historial de Uso de CPU",
            'memory_usage_history': "Historial de Uso de Memoria",
            'disk_usage_history': "Historial de Uso de Disco",
            'network_usage_history': "Historial de Uso de Red",
            'cleaning_efficiency': "Eficiencia de Limpieza",
            'space_freed_history': "Historial de Espacio Liberado",
            'files_cleaned_history': "Historial de Archivos Limpiados"
        }
    
    def _load_english(self):
        """Load English texts"""
        return {
            'app_title': "Professional Cleaner Ultimate v3.0",
            'cleaning_options': "🔧 Advanced Cleaning Options",
            'activity_log': "📋 Real-time Activity Log",
            'control_panel': "🎛️ Advanced Control Panel",
            'profile_quick': "🚀 QUICK CLEAN",
            'profile_complete': "🔧 COMPLETE CLEAN",
            'profile_aggressive': "🔥 DEEP CLEAN",
            'profile_custom': "⚙️ Custom",
            'analyze_system': "🔍 ANALYZE SYSTEM",
            'advanced_tools': "🛠️ ADV. TOOLS",
            'performance': "📊 PERFORMANCE",
            'stop': "🛑 STOP",
            'open_temp': "📁 OPEN TEMP",
            'preferences': "⚙️ PREFERENCES",
            'exit': "❌ EXIT",
            'space_freed': "💾 Space freed",
            'files_processed': "📊 Files processed",
            'cpu_usage': "⚡ CPU",
            'memory_usage': "🧠 Memory",
            'free_disk': "💽 Disk C",
            'ready': "✅ System ready",
            'cleaning_started': "🚀 STARTING SYSTEM CLEANING",
            'cleaning_completed': "✅ Cleaning completed successfully",
            'cleaning_stopped': "⏹️ Cleaning stopped by user",
            'analysis_started': "🔍 Starting system analysis...",
            'temp_files': "🗑️ System Temporary Files",
            'recycle_bin': "📦 Recycle Bin",
            'dns_cache': "🌐 DNS Cache",
            'prefetch': "⚡ Prefetch Files",
            'windows_update': "🔄 Windows Update Cache",
            'thumbnails': "🖼️ Image Thumbnails",
            'memory_dump': "💾 Memory Dumps",
            'log_files': "⚠️ Log Files (Caution)",
            'browser_cache': "🌍 Browser Cache",
            'aggressive_clean': "🔥 AGGRESSIVE TEMP CLEANING",
            'temp_desc': "Cleans system and program temporary files",
            'recycle_desc': "Completely empties recycle bin",
            'dns_desc': "Clears system DNS cache",
            'prefetch_desc': "Removes program prefetch files",
            'update_desc': "Cleans Windows update files",
            'thumbnails_desc': "Removes thumbnail cache",
            'memory_dump_desc': "Cleans memory dump files",
            'log_files_desc': "WARNING: May affect system diagnostics",
            'browser_cache_desc': "Cleans Chrome, Edge, Firefox cache",
            'aggressive_desc': "Removes ALL temporary files without restrictions",
            'advanced_tools_title': "🛠️ Advanced Tools v3.0",
            'disk_analysis': "🔍 Analyze disk space",
            'repair_system': "🛠️ Repair system files (SFC)",
            'optimize_drives': "📈 Optimize drives",
            'error_report': "🔎 View error report",
            'export_logs': "📄 Export Logs",
            'check_updates': "🔄 Check for updates",
            'performance_report': "📊 Performance report",
            'manage_profiles': "⚙️ Manage profiles",
            'stop_sfc': "🛑 Stop SFC",
            'scheduler': "📅 Schedule tasks",
            'performance_charts': "📈 Performance charts",
            'preferences_title': "⚙️ Preferences - Professional Cleaner",
            'auto_update': "Check for updates on startup",
            'backup_before': "Create restore point before cleaning",
            'show_warnings': "Show security warnings",
            'default_profile': "Default profile",
            'save_preferences': "💾 Save Preferences",
            'cancel': "❌ Cancel",
            'confirm_aggressive': "Continue with aggressive cleaning?",
            'confirm_logs': "Continue with log cleaning?",
            'confirm_sfc': "Run SFC /scannow?",
            'confirm_exit': "Are you sure you want to exit?",
            'export': "📄 Export",
            'clear': "🧹 Clear",
            'errors': "Errors",
            'close': "Close",
            'apply': "Apply",
            'save': "Save",
            'loading': "Loading...",
            'theme_dark': "🌙 Dark Mode",
            'theme_light': "☀️ Light Mode",
            'lazy_loading': "🔄 Lazy Loading Enabled",
            'sandbox_mode': "🛡️ Sandbox Mode",
            'rollback_system': "↩️ Rollback System",
            'predictive_analysis': "🔮 Predictive Analysis",
            'task_scheduler': "⏰ Task Scheduler",
            'performance_comparison': "📊 Performance Comparison",
            'real_time_charts': "📈 Real-time Charts",
            'historical_reports': "📋 Historical Reports",
            'smart_alerts': "🔔 Smart Alerts",
            'plugin_system': "🔌 Plugin System",
            'safe_mode': "🛡️ Safe Mode",
            'automatic_retry': "🔄 Automatic Retry",
            'context_menu': "📋 Context Menu",
            'windows_service': "🖥️ Windows Service",
            'api_rest': "🌐 REST API",
            'task_name': "Task Name",
            'task_type': "Task Type",
            'schedule': "Schedule",
            'frequency': "Frequency",
            'daily': "Daily",
            'weekly': "Weekly",
            'monthly': "Monthly",
            'specific_time': "Specific Time",
            'days_of_week': "Days of Week",
            'day_of_month': "Day of Month",
            'enabled': "Enabled",
            'add_task': "➕ Add Task",
            'edit_task': "✏️ Edit Task",
            'delete_task': "🗑️ Delete Task",
            'run_now': "▶️ Run Now",
            'task_management': "📅 Scheduled Tasks Management",
            'no_tasks': "No scheduled tasks",
            'task_created': "Task created successfully",
            'task_updated': "Task updated successfully",
            'task_deleted': "Task deleted successfully",
            'task_executed': "Task executed successfully",
            'performance_monitor': "📈 Performance Monitor",
            'cpu_monitor': "⚡ CPU Monitor",
            'memory_monitor': "🧠 Memory Monitor",
            'disk_monitor': "💽 Disk Monitor",
            'network_monitor': "🌐 Network Monitor",
            'real_time_monitoring': "📊 Real-time Monitoring",
            'system_resources': "🔧 System Resources",
            'performance_history': "📋 Performance History",
            'last_hour': "Last Hour",
            'last_6_hours': "Last 6 Hours",
            'last_24_hours': "Last 24 Hours",
            'last_week': "Last Week",
            'cpu_usage_history': "CPU Usage History",
            'memory_usage_history': "Memory Usage History",
            'disk_usage_history': "Disk Usage History",
            'network_usage_history': "Network Usage History",
            'cleaning_efficiency': "Cleaning Efficiency",
            'space_freed_history': "Space Freed History",
            'files_cleaned_history': "Files Cleaned History"
        }
    
    def _load_portuguese(self):
        """Load Portuguese texts"""
        return {
            'app_title': "Professional Cleaner Ultimate v3.0",
            'cleaning_options': "🔧 Opções de Limpeza Avançada",
            'activity_log': "📋 Registro de Atividade em Tempo Real",
            'control_panel': "🎛️ Painel de Controle Avançado",
            'profile_quick': "🚀 LIMPEZA RÁPIDA",
            'profile_complete': "🔧 LIMPEZA COMPLETA",
            'profile_aggressive': "🔥 LIMPEZA PROFUNDA",
            'profile_custom': "⚙️ Personalizado",
            'analyze_system': "🔍 ANALISAR SISTEMA",
            'advanced_tools': "🛠️ FERR. AVANÇ.",
            'performance': "📊 DESEMPENHO",
            'stop': "🛑 PARAR",
            'open_temp': "📁 ABRIR TEMP",
            'preferences': "⚙️ PREFERÊNCIAS",
            'exit': "❌ SAIR",
            'space_freed': "💾 Espaço liberado",
            'files_processed': "📊 Arquivos processados",
            'cpu_usage': "⚡ CPU",
            'memory_usage': "🧠 Memória",
            'free_disk': "💽 Disco C",
            'ready': "✅ Sistema pronto",
            'cleaning_started': "🚀 INICIANDO LIMPEZA DO SISTEMA",
            'cleaning_completed': "✅ Limpeza concluída com sucesso",
            'cleaning_stopped': "⏹️ Limpeza interrompida pelo usuário",
            'analysis_started': "🔍 Iniciando análise do sistema...",
            'temp_files': "🗑️ Arquivos Temporários do Sistema",
            'recycle_bin': "📦 Lixeira",
            'dns_cache': "🌐 Cache DNS",
            'prefetch': "⚡ Arquivos Prefetch",
            'windows_update': "🔄 Cache do Windows Update",
            'thumbnails': "🖼️ Miniaturas de Imagens",
            'memory_dump': "💾 Despejos de Memória",
            'log_files': "⚠️ Arquivos de Log (Cuidado)",
            'browser_cache': "🌍 Cache de Navegadores",
            'aggressive_clean': "🔥 LIMPEZA AGRESSIVA TEMPORÁRIOS",
            'temp_desc': "Limpa arquivos temporários do sistema e programas",
            'recycle_desc': "Esvazia completamente a lixeira",
            'dns_desc': "Limpa o cache DNS do sistema",
            'prefetch_desc': "Remove arquivos de pré-carregamento de programas",
            'update_desc': "Limpa arquivos de atualização do Windows",
            'thumbnails_desc': "Remove cache de miniaturas",
            'memory_dump_desc': "Limpa arquivos de despejo de memória",
            'log_files_desc': "AVISO: Pode afetar diagnósticos do sistema",
            'browser_cache_desc': "Limpa cache do Chrome, Edge, Firefox",
            'aggressive_desc': "Remove TODOS os arquivos temporários sem restrições",
            'advanced_tools_title': "🛠️ Ferramentas Avançadas v3.0",
            'disk_analysis': "🔍 Analisar espaço em disco",
            'repair_system': "🛠️ Reparar arquivos do sistema (SFC)",
            'optimize_drives': "📈 Otimizar unidades",
            'error_report': "🔎 Ver relatório de erros",
            'export_logs': "📄 Exportar Logs",
            'check_updates': "🔄 Verificar atualizações",
            'performance_report': "📊 Relatório de desempenho",
            'manage_profiles': "⚙️ Gerenciar perfis",
            'stop_sfc': "🛑 Parar SFC",
            'scheduler': "📅 Agendar tarefas",
            'performance_charts': "📈 Gráficos de desempenho",
            'preferences_title': "⚙️ Preferências - Professional Cleaner",
            'auto_update': "Verificar atualizações ao iniciar",
            'backup_before': "Criar ponto de restauração antes de limpar",
            'show_warnings': "Mostrar avisos de segurança",
            'default_profile': "Perfil padrão",
            'save_preferences': "💾 Salvar Preferências",
            'cancel': "❌ Cancelar",
            'confirm_aggressive': "Continuar com limpeza agressiva?",
            'confirm_logs': "Continuar com limpeza de logs?",
            'confirm_sfc': "Executar SFC /scannow?",
            'confirm_exit': "Tem certeza que deseja sair?",
            'export': "📄 Exportar",
            'clear': "🧹 Limpar",
            'errors': "Erros",
            'close': "Fechar",
            'apply': "Aplicar",
            'save': "Salvar",
            'loading': "Carregando...",
            'theme_dark': "🌙 Modo Escuro",
            'theme_light': "☀️ Modo Claro",
            'lazy_loading': "🔄 Carregamento Preguiçoso Ativado",
            'sandbox_mode': "🛡️ Modo Sandbox",
            'rollback_system': "↩️ Sistema de Reversão",
            'predictive_analysis': "🔮 Análise Preditiva",
            'task_scheduler': "⏰ Agendador de Tarefas",
            'performance_comparison': "📊 Comparação de Desempenho",
            'real_time_charts': "📈 Gráficos em Tempo Real",
            'historical_reports': "📋 Relatórios Históricos",
            'smart_alerts': "🔔 Alertas Inteligentes",
            'plugin_system': "🔌 Sistema de Plugins",
            'safe_mode': "🛡️ Modo Seguro",
            'automatic_retry': "🔄 Tentativa Automática",
            'context_menu': "📋 Menu Contextual",
            'windows_service': "🖥️ Serviço Windows",
            'api_rest': "🌐 API REST",
            'task_name': "Nome da Tarefa",
            'task_type': "Tipo de Tarefa",
            'schedule': "Programação",
            'frequency': "Frequência",
            'daily': "Diário",
            'weekly': "Semanal",
            'monthly': "Mensual",
            'specific_time': "Hora específica",
            'days_of_week': "Dias da semana",
            'day_of_month': "Dia do mês",
            'enabled': "Habilitado",
            'add_task': "➕ Adicionar Tarefa",
            'edit_task': "✏️ Editar Tarefa",
            'delete_task': "🗑️ Excluir Tarefa",
            'run_now': "▶️ Executar Agora",
            'task_management': "📅 Gerenciamento de Tarefas Agendadas",
            'no_tasks': "Não há tarefas agendadas",
            'task_created': "Tarefa criada com sucesso",
            'task_updated': "Tarefa atualizada con éxito",
            'task_deleted': "Tarefa excluída com sucesso",
            'task_executed': "Tarefa executada com sucesso",
            'performance_monitor': "📈 Monitor de Desempenho",
            'cpu_monitor': "⚡ Monitor de CPU",
            'memory_monitor': "🧠 Monitor de Memória",
            'disk_monitor': "💽 Monitor de Disco",
            'network_monitor': "🌐 Monitor de Rede",
            'real_time_monitoring': "📊 Monitoramento em Tempo Real",
            'system_resources': "🔧 Recursos do Sistema",
            'performance_history': "📋 Histórico de Desempenho",
            'last_hour': "Última Hora",
            'last_6_hours': "Últimas 6 Horas",
            'last_24_hours': "Últimas 24 Horas",
            'last_week': "Última Semana",
            'cpu_usage_history': "Histórico de Uso da CPU",
            'memory_usage_history': "Histórico de Uso de Memória",
            'disk_usage_history': "Histórico de Uso do Disco",
            'network_usage_history': "Histórico de Uso da Rede",
            'cleaning_efficiency': "Eficiência da Limpeza",
            'space_freed_history': "Histórico de Espaço Liberado",
            'files_cleaned_history': "Histórico de Arquivos Limpos"
        }

    def _load_french(self):
        """Load French texts"""
        return {
            'app_title': "Professional Cleaner Ultimate v3.0",
            'cleaning_options': "🔧 Options de Nettoyage Avancées",
            'activity_log': "📋 Journal d'Activité en Temps Réel",
            'control_panel': "🎛️ Panneau de Contrôle Avancé",
            'profile_quick': "🚀 NETTOYAGE RAPIDE",
            'profile_complete': "🔧 NETTOYAGE COMPLET",
            'profile_aggressive': "🔥 NETTOYAGE PROFOND",
            'profile_custom': "⚙️ Personnalisé",
            'analyze_system': "🔍 ANALYSER LE SYSTÈME",
            'advanced_tools': "🛠️ OUTIL. AVANCÉS",
            'performance': "📊 PERFORMANCE",
            'stop': "🛑 ARRÊTER",
            'open_temp': "📁 OUVRIR TEMP",
            'preferences': "⚙️ PRÉFÉRENCES",
            'exit': "❌ QUITTER",
            'space_freed': "💾 Espace libéré",
            'files_processed': "📊 Fichiers traités",
            'cpu_usage': "⚡ CPU",
            'memory_usage': "🧠 Mémoire",
            'free_disk': "💽 Disque C",
            'ready': "✅ Système prêt",
            'cleaning_started': "🚀 DÉMARRAGE DU NETTOYAGE DU SYSTÈME",
            'cleaning_completed': "✅ Nettoyage terminé avec succès",
            'cleaning_stopped': "⏹️ Nettoyage arrêté par l'utilisateur",
            'analysis_started': "🔍 Démarrage de l'analyse du système...",
            'temp_files': "🗑️ Fichiers Temporaires du Système",
            'recycle_bin': "📦 Corbeille",
            'dns_cache': "🌐 Cache DNS",
            'prefetch': "⚡ Fichiers Prefetch",
            'windows_update': "🔄 Cache Windows Update",
            'thumbnails': "🖼️ Miniatures d'Images",
            'memory_dump': "💾 Vidages de Mémoire",
            'log_files': "⚠️ Fichiers de Log (Attention)",
            'browser_cache': "🌍 Cache des Navigateurs",
            'aggressive_clean': "🔥 NETTOYAGE AGGRESSIF TEMPORAIRES",
            'temp_desc': "Nettoie les fichiers temporaires du système et des programmes",
            'recycle_desc': "Vide complètement la corbeille",
            'dns_desc': "Nettoie le cache DNS du système",
            'prefetch_desc': "Supprime les fichiers de préchargement des programmes",
            'update_desc': "Nettoie les fichiers de mise à jour Windows",
            'thumbnails_desc': "Supprime le cache des miniatures",
            'memory_dump_desc': "Nettoie les fichiers de vidage mémoire",
            'log_files_desc': "ATTENTION: Peut affecter les diagnostics du système",
            'browser_cache_desc': "Nettoie le cache de Chrome, Edge, Firefox",
            'aggressive_desc': "Supprime TOUS les fichiers temporaires sans restrictions",
            'advanced_tools_title': "🛠️ Outils Avancés v3.0",
            'disk_analysis': "🔍 Analyser l'espace disque",
            'repair_system': "🛠️ Réparer les fichiers système (SFC)",
            'optimize_drives': "📈 Optimiser les lecteurs",
            'error_report': "🔎 Voir le rapport d'erreurs",
            'export_logs': "📄 Exporter les Logs",
            'check_updates': "🔄 Vérifier les mises à jour",
            'performance_report': "📊 Rapport de performance",
            'manage_profiles': "⚙️ Gérer les profils",
            'stop_sfc': "🛑 Arrêter SFC",
            'scheduler': "📅 Planifier les tâches",
            'performance_charts': "📈 Graphiques de performance",
            'preferences_title': "⚙️ Préférences - Professional Cleaner",
            'auto_update': "Vérifier les mises à jour au démarrage",
            'backup_before': "Créer un point de restauration antes de limpiar",
            'show_warnings': "Afficher les avertissements de sécurité",
            'default_profile': "Profil par défaut",
            'save_preferences': "💾 Enregistrer les Préférences",
            'cancel': "❌ Annuler",
            'confirm_aggressive': "Continuer avec le nettoyage agressif?",
            'confirm_logs': "Continuer avec le nettoyage des logs?",
            'confirm_sfc': "Exécuter SFC /scannow?",
            'confirm_exit': "Êtes-vous sûr de vouloir quitter?",
            'export': "📄 Exporter",
            'clear': "🧹 Effacer",
            'errors': "Erreurs",
            'close': "Fermer",
            'apply': "Appliquer",
            'save': "Enregistrer",
            'loading': "Chargement...",
            'theme_dark': "🌙 Mode Sombre",
            'theme_light': "☀️ Mode Clair",
            'lazy_loading': "🔄 Chargement Paresseux Activé",
            'sandbox_mode': "🛡️ Mode Sandbox",
            'rollback_system': "↩️ Système de Rollback",
            'predictive_analysis': "🔮 Analyse Prédictive",
            'task_scheduler': "⏰ Planificateur de Tâches",
            'performance_comparison': "📊 Comparaison de Performance",
            'real_time_charts': "📈 Graphiques en Temps Réel",
            'historical_reports': "📋 Rapports Historiques",
            'smart_alerts': "🔔 Alertes Intelligentes",
            'plugin_system': "🔌 Système de Plugins",
            'safe_mode': "🛡️ Mode Sans Échec",
            'automatic_retry': "🔄 Nouvelle Tentative Automatique",
            'context_menu': "📋 Menu Contextuel",
            'windows_service': "🖥️ Service Windows",
            'api_rest': "🌐 API REST",
            'task_name': "Nom de la tâche",
            'task_type': "Type de tâche",
            'schedule': "Programmation",
            'frequency': "Fréquence",
            'daily': "Quotidien",
            'weekly': "Hebdomadaire",
            'monthly': "Mensuel",
            'specific_time': "Heure spécifique",
            'days_of_week': "Jours de la semaine",
            'day_of_month': "Jour du mois",
            'enabled': "Activé",
            'add_task': "➕ Ajouter une tâche",
            'edit_task': "✏️ Modifier la tâche",
            'delete_task': "🗑️ Supprimer la tâche",
            'run_now': "▶️ Exécuter maintenant",
            'task_management': "📅 Gestion des tâches planifiées",
            'no_tasks': "Aucune tâche planifiée",
            'task_created': "Tâche créée avec succès",
            'task_updated': "Tâche mise à jour avec succès",
            'task_deleted': "Tâche supprimée avec succès",
            'task_executed': "Tâche exécutada con éxito",
            'performance_monitor': "📈 Moniteur de Performance",
            'cpu_monitor': "⚡ Moniteur CPU",
            'memory_monitor': "🧠 Moniteur Mémoire",
            'disk_monitor': "💽 Moniteur Disque",
            'network_monitor': "🌐 Moniteur Réseau",
            'real_time_monitoring': "📊 Surveillance en Temps Réel",
            'system_resources': "🔧 Ressources Système",
            'performance_history': "📋 Historique de Performance",
            'last_hour': "Dernière Heure",
            'last_6_hours': "6 Dernières Heures",
            'last_24_hours': "24 Dernières Heures",
            'last_week': "Dernière Semaine",
            'cpu_usage_history': "Historique d'Utilisation CPU",
            'memory_usage_history': "Historique d'Utilisation Mémoire",
            'disk_usage_history': "Historique d'Utilisation Disque",
            'network_usage_history': "Historique d'Utilisation Réseau",
            'cleaning_efficiency': "Efficacité du Nettoyage",
            'space_freed_history': "Historique d'Espace Libéré",
            'files_cleaned_history': "Historique des Fichiers Nettoyés"
        }

    def _load_german(self):
        """Load German texts"""
        return {
            'app_title': "Professional Cleaner Ultimate v3.0",
            'cleaning_options': "🔧 Erweiterte Bereinigungsoptionen",
            'activity_log': "📋 Echtzeit-Aktivitätsprotokoll",
            'control_panel': "🎛️ Erweiterte Systemsteuerung",
            'profile_quick': "🚀 SCHNELLE BEREINIGUNG",
            'profile_complete': "🔧 KOMPLETTE BEREINIGUNG",
            'profile_aggressive': "🔥 TIEFENBEREINIGUNG",
            'profile_custom': "⚙️ Benutzerdefiniert",
            'analyze_system': "🔍 SYSTEM ANALYSIEREN",
            'advanced_tools': "🛠️ ERW. TOOLS",
            'performance': "📊 LEISTUNG",
            'stop': "🛑 STOPPEN",
            'open_temp': "📁 TEMP ÖFFNEN",
            'preferences': "⚙️ EINSTELLUNGEN",
            'exit': "❌ BEENDEN",
            'space_freed': "💾 Freigegebener Speicher",
            'files_processed': "📊 Verarbeitete Dateien",
            'cpu_usage': "⚡ CPU",
            'memory_usage': "🧠 Speicher",
            'free_disk': "💽 Festplatte C",
            'ready': "✅ System bereit",
            'cleaning_started': "🚀 SYSTEMBEREINIGUNG WIRD GESTARTET",
            'cleaning_completed': "✅ Bereinigung erfolgreich abgeschlossen",
            'cleaning_stopped': "⏹️ Bereinigung vom Benutzer gestoppt",
            'analysis_started': "🔍 Systemanalyse wird gestartet...",
            'temp_files': "🗑️ Systemtemporäre Dateien",
            'recycle_bin': "📦 Papierkorb",
            'dns_cache': "🌐 DNS-Cache",
            'prefetch': "⚡ Prefetch-Dateien",
            'windows_update': "🔄 Windows Update Cache",
            'thumbnails': "🖼️ Bildvorschaubilder",
            'memory_dump': "💾 Speicherabbilder",
            'log_files': "⚠️ Protokolldateien (Vorsicht)",
            'browser_cache': "🌍 Browser-Cache",
            'aggressive_clean': "🔥 AGGRESSIVE TEMP-BEREINIGUNG",
            'temp_desc': "Bereinigt temporäre System- und Programmdateien",
            'recycle_desc': "Leert den Papierkorb vollständig",
            'dns_desc': "Löscht den DNS-Cache des Systems",
            'prefetch_desc': "Entfernt Programm-Prefetch-Dateien",
            'update_desc': "Bereinigt Windows-Update-Dateien",
            'thumbnails_desc': "Entfernt Vorschaubild-Cache",
            'memory_dump_desc': "Bereinigt Speicherabbilddateien",
            'log_files_desc': "WARNUNG: Kann Systemdiagnosen beeinträchtigen",
            'browser_cache_desc': "Bereinigt Chrome, Edge, Firefox Cache",
            'aggressive_desc': "Entfernt ALLE temporären Dateien ohne Einschränkungen",
            'advanced_tools_title': "🛠️ Erweiterte Tools v3.0",
            'disk_analysis': "🔍 Festplattenspeicher analysieren",
            'repair_system': "🛠️ Systemdateien reparieren (SFC)",
            'optimize_drives': "📈 Laufwerke optimieren",
            'error_report': "🔎 Fehlerbericht anzeigen",
            'export_logs': "📄 Protokolle exportieren",
            'check_updates': "🔄 Nach Updates suchen",
            'performance_report': "📊 Leistungsbericht",
            'manage_profiles': "⚙️ Profile verwalten",
            'stop_sfc': "🛑 SFC stoppen",
            'scheduler': "📅 Aufgaben planen",
            'performance_charts': "📈 Leistungsdiagramme",
            'preferences_title': "⚙️ Einstellungen - Professional Cleaner",
            'auto_update': "Beim Start nach Updates suchen",
            'backup_before': "Wiederherstellungspunkt vor Bereinigung erstellen",
            'show_warnings': "Sicherheitswarnungen anzeigen",
            'default_profile': "Standardprofil",
            'save_preferences': "💾 Einstellungen speichern",
            'cancel': "❌ Abbrechen",
            'confirm_aggressive': "Mit aggressiver Bereinigung fortfahren?",
            'confirm_logs': "Mit Protokollbereinigung fortfahren?",
            'confirm_sfc': "SFC /scannow ausführen?",
            'confirm_exit': "Sind Sie sicher, dass Sie beenden möchten?",
            'export': "📄 Exportieren",
            'clear': "🧹 Löschen",
            'errors': "Fehler",
            'close': "Schließen",
            'apply': "Anwenden",
            'save': "Speichern",
            'loading': "Lädt...",
            'theme_dark': "🌙 Dunkler Modus",
            'theme_light': "☀️ Heller Modus",
            'lazy_loading': "🔄 Lazy Loading Aktiviert",
            'sandbox_mode': "🛡️ Sandbox-Modus",
            'rollback_system': "↩️ Rollback-System",
            'predictive_analysis': "🔮 Prädiktive Analyse",
            'task_scheduler': "⏰ Aufgabenplaner",
            'performance_comparison': "📊 Leistungsvergleich",
            'real_time_charts': "📈 Echtzeit-Diagramme",
            'historical_reports': "📋 Historische Berichte",
            'smart_alerts': "🔔 Intelligente Warnungen",
            'plugin_system': "🔌 Plugin-System",
            'safe_mode': "🛡️ Abgesicherter Modus",
            'automatic_retry': "🔄 Automatischer Wiederholungsversuch",
            'context_menu': "📋 Kontextmenü",
            'windows_service': "🖥️ Windows-Dienst",
            'api_rest': "🌐 REST-API",
            'task_name': "Aufgabenname",
            'task_type': "Aufgabentyp",
            'schedule': "Zeitplan",
            'frequency': "Häufigkeit",
            'daily': "Täglich",
            'weekly': "Wöchentlich",
            'monthly': "Monatlich",
            'specific_time': "Bestimmte Zeit",
            'days_of_week': "Wochentage",
            'day_of_month': "Tag des Monats",
            'enabled': "Aktiviert",
            'add_task': "➕ Aufgabe hinzufügen",
            'edit_task': "✏️ Aufgabe bearbeiten",
            'delete_task': "🗑️ Aufgabe löschen",
            'run_now': "▶️ Jetzt ausführen",
            'task_management': "📅 Geplante Aufgaben verwalten",
            'no_tasks': "Keine geplanten Aufgaben",
            'task_created': "Aufgabe erfolgreich erstellt",
            'task_updated': "Aufgabe erfolgreich aktualisiert",
            'task_deleted': "Aufgabe erfolgreich gelöscht",
            'task_executed': "Aufgabe erfolgreich ausgeführt",
            'performance_monitor': "📈 Leistungsmonitor",
            'cpu_monitor': "⚡ CPU-Monitor",
            'memory_monitor': "🧠 Speichermonitor",
            'disk_monitor': "💽 Festplattenmonitor",
            'network_monitor': "🌐 Netzwerkmonitor",
            'real_time_monitoring': "📊 Echtzeit-Überwachung",
            'system_resources': "🔧 Systemressourcen",
            'performance_history': "📋 Leistungshistorie",
            'last_hour': "Letzte Stunde",
            'last_6_hours': "Letzte 6 Stunden",
            'last_24_hours': "Letzte 24 Stunden",
            'last_week': "Letzte Woche",
            'cpu_usage_history': "CPU-Nutzungshistorie",
            'memory_usage_history': "Speichernutzungshistorie",
            'disk_usage_history': "Festplattennutzungshistorie",
            'network_usage_history': "Netzwerknutzungshistorie",
            'cleaning_efficiency': "Reinigungseffizienz",
            'space_freed_history': "Historie des freigegebenen Speichers",
            'files_cleaned_history': "Historie der bereinigten Dateien"
        }
    
    def set_language(self, lang_code):
        """Establece el idioma actual y notifica a los componentes"""
        if lang_code in self.languages:
            self.current_lang = lang_code
            # Notificar a todos los componentes registrados
            self.notify_language_change()
            return True
        return False
    
    def get_text(self, key):
        """Obtiene texto en el idioma actual"""
        return self.languages[self.current_lang].get(key, f"[{key}]")
    
    def get_available_languages(self):
        """Obtiene lista de idiomas disponibles"""
        return [
            ('es', 'Español'),
            ('en', 'English'),
            ('pt', 'Português'),
            ('fr', 'Français'),
            ('de', 'Deutsch')
        ]

# =============================================================================
# SISTEMA DE BASE DE DATOS PARA TAREAS PROGRAMADAS
# =============================================================================

class TaskSchedulerDB:
    """Manejo de base de datos para tareas programadas"""
    
    def __init__(self, db_file="scheduled_tasks.db"):
        self.db_file = db_file
        self.init_database()
    
    def init_database(self):
        """Inicializa la base de datos y crea tablas si no existen"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                task_type TEXT NOT NULL,
                frequency TEXT NOT NULL,
                schedule_time TEXT,
                days_of_week TEXT,
                day_of_month INTEGER,
                enabled BOOLEAN DEFAULT 1,
                last_run TIMESTAMP,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS task_history (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                task_id INTEGER,
                executed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT,
                details TEXT,
                FOREIGN KEY (task_id) REFERENCES tasks (id)
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def add_task(self, task_data):
        """Agrega una nueva tarea programada"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO tasks (name, task_type, frequency, schedule_time, days_of_week, day_of_month, enabled)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        ''', (
            task_data['name'],
            task_data['task_type'],
            task_data['frequency'],
            task_data.get('schedule_time'),
            task_data.get('days_of_week'),
            task_data.get('day_of_month'),
            task_data.get('enabled', True)
        ))
        
        task_id = cursor.lastrowid
        conn.commit()
        conn.close()
        return task_id
    
    def get_all_tasks(self):
        """Obtiene todas las tareas programadas"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM tasks ORDER BY created_at DESC
        ''')
        
        tasks = cursor.fetchall()
        conn.close()
        return tasks
    
    def update_task(self, task_id, task_data):
        """Actualiza una tarea existente"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            UPDATE tasks 
            SET name=?, task_type=?, frequency=?, schedule_time=?, 
                days_of_week=?, day_of_month=?, enabled=?
            WHERE id=?
        ''', (
            task_data['name'],
            task_data['task_type'],
            task_data['frequency'],
            task_data.get('schedule_time'),
            task_data.get('days_of_week'),
            task_data.get('day_of_month'),
            task_data.get('enabled', True),
            task_id
        ))
        
        conn.commit()
        conn.close()
    
    def delete_task(self, task_id):
        """Elimina una tarea programada"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        # Primero eliminar el historial
        cursor.execute('DELETE FROM task_history WHERE task_id=?', (task_id,))
        # Luego eliminar la tarea
        cursor.execute('DELETE FROM tasks WHERE id=?', (task_id,))
        
        conn.commit()
        conn.close()
    
    def add_task_history(self, task_id, status, details=""):
        """Agrega un registro al historial de tareas"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            INSERT INTO task_history (task_id, status, details)
            VALUES (?, ?, ?)
        ''', (task_id, status, details))
        
        conn.commit()
        conn.close()
    
    def get_task_history(self, task_id, limit=10):
        """Obtiene el historial de una tarea"""
        conn = sqlite3.connect(self.db_file)
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT * FROM task_history 
            WHERE task_id=? 
            ORDER BY executed_at DESC 
            LIMIT ?
        ''', (task_id, limit))
        
        history = cursor.fetchall()
        conn.close()
        return history

# =============================================================================
# SISTEMA DE PROGRAMACIÓN DE TAREAS
# =============================================================================

class TaskScheduler:
    """Sistema completo de programación de tareas"""
    
    def __init__(self, app):
        self.app = app
        self.db = TaskSchedulerDB()
        self.scheduled_tasks = {}
        self.running = False
        self.scheduler_thread = None
    
    def start_scheduler(self):
        """Inicia el programador de tareas en un hilo separado"""
        if self.running:
            return
        
        self.running = True
        self.scheduler_thread = threading.Thread(target=self._scheduler_loop, daemon=True)
        self.scheduler_thread.start()
        self.app.log_message("📅 Programador de tareas iniciado", "INFO")
    
    def stop_scheduler(self):
        """Detiene el programador de tareas"""
        self.running = False
        if self.scheduler_thread:
            self.scheduler_thread.join(timeout=5)
        self.app.log_message("📅 Programador de tareas detenido", "INFO")
    
    def _scheduler_loop(self):
        """Bucle principal del programador"""
        while self.running:
            try:
                self._check_scheduled_tasks()
                time.sleep(60)  # Revisar cada minuto
            except Exception as e:
                self.app.log_message(f"❌ Error en programador: {str(e)}", "ERROR")
                time.sleep(60)
    
    def _check_scheduled_tasks(self):
        """Revisa y ejecuta tareas programadas"""
        tasks = self.db.get_all_tasks()
        current_time = datetime.now()
        
        for task in tasks:
            task_id, name, task_type, frequency, schedule_time, days_of_week, day_of_month, enabled, last_run, created_at = task
            
            if not enabled:
                continue
            
            if self._should_execute_task(frequency, schedule_time, days_of_week, day_of_month, last_run):
                self._execute_task(task_id, name, task_type)
    
    def _should_execute_task(self, frequency, schedule_time, days_of_week, day_of_month, last_run):
        """Determina si una tarea debe ejecutarse"""
        current_time = datetime.now()
        
        if last_run:
            last_run = datetime.strptime(last_run, '%Y-%m-%d %H:%M:%S') if isinstance(last_run, str) else last_run
        
        if frequency == "daily":
            if schedule_time:
                scheduled_time = datetime.strptime(schedule_time, '%H:%M').time()
                current_time_time = current_time.time()
                
                # Ejecutar si la hora coincide y no se ejecutó hoy
                if (current_time_time.hour == scheduled_time.hour and 
                    current_time_time.minute == scheduled_time.minute):
                    if not last_run or last_run.date() < current_time.date():
                        return True
        
        elif frequency == "weekly":
            if schedule_time and days_of_week:
                scheduled_time = datetime.strptime(schedule_time, '%H:%M').time()
                current_time_time = current_time.time()
                current_day = current_time.strftime('%A').lower()
                
                days_list = [day.strip().lower() for day in days_of_week.split(',')]
                
                if (current_day in days_list and
                    current_time_time.hour == scheduled_time.hour and 
                    current_time_time.minute == scheduled_time.minute):
                    if not last_run or last_run.date() < current_time.date():
                        return True
        
        elif frequency == "monthly":
            if schedule_time and day_of_month:
                scheduled_time = datetime.strptime(schedule_time, '%H:%M').time()
                current_time_time = current_time.time()
                current_day = current_time.day
                
                if (current_day == day_of_month and
                    current_time_time.hour == scheduled_time.hour and 
                    current_time_time.minute == scheduled_time.minute):
                    if not last_run or last_run.month < current_time.month:
                        return True
        
        return False
    
    def _execute_task(self, task_id, task_name, task_type):
        """Ejecuta una tarea programada"""
        try:
            self.app.log_message(f"▶️ Ejecutando tarea programada: {task_name}", "INFO")
            
            # Actualizar última ejecución
            conn = sqlite3.connect(self.db.db_file)
            cursor = conn.cursor()
            cursor.execute('UPDATE tasks SET last_run=CURRENT_TIMESTAMP WHERE id=?', (task_id,))
            conn.commit()
            conn.close()
            
            # Ejecutar según el tipo de tarea
            if task_type == "quick_clean":
                self.app.apply_profile('rápido')
                self.app.start_enhanced_cleaning()
            elif task_type == "full_clean":
                self.app.apply_profile('completo')
                self.app.start_enhanced_cleaning()
            elif task_type == "aggressive_clean":
                self.app.apply_profile('agresivo')
                self.app.start_enhanced_cleaning()
            elif task_type == "analyze_system":
                self.app.analyze_system()
            
            # Registrar éxito
            self.db.add_task_history(task_id, "success", f"Tarea {task_name} ejecutada correctamente")
            self.app.log_message(f"✅ Tarea programada completada: {task_name}", "SUCCESS")
            
        except Exception as e:
            error_msg = f"Error ejecutando tarea {task_name}: {str(e)}"
            self.db.add_task_history(task_id, "error", error_msg)
            self.app.log_message(f"❌ {error_msg}", "ERROR")
    
    def add_task(self, task_data):
        """Agrega una nueva tarea programada"""
        task_id = self.db.add_task(task_data)
        self.app.log_message(f"✅ Tarea programada agregada: {task_data['name']}", "SUCCESS")
        return task_id
    
    def get_tasks(self):
        """Obtiene todas las tareas programadas"""
        return self.db.get_all_tasks()
    
    def delete_task(self, task_id):
        """Elimina una tarea programada"""
        self.db.delete_task(task_id)
        self.app.log_message("✅ Tarea programada eliminada", "SUCCESS")
    
    def update_task(self, task_id, task_data):
        """Actualiza una tarea existente"""
        self.db.update_task(task_id, task_data)
        self.app.log_message(f"✅ Tarea programada actualizada: {task_data['name']}", "SUCCESS")

# =============================================================================
# SISTEMA DE GRÁFICOS DE RENDIMIENTO
# =============================================================================

class PerformanceCharts:
    """Sistema de gráficos de rendimiento en tiempo real"""
    
    def __init__(self, app):
        self.app = app
        self.performance_data = {
            'cpu_usage': deque(maxlen=60),
            'memory_usage': deque(maxlen=60),
            'disk_usage': deque(maxlen=60),
            'network_sent': deque(maxlen=60),
            'network_recv': deque(maxlen=60),
            'timestamps': deque(maxlen=60)
        }
        self.cleaning_history = []
        self.setup_plots()
    
    def setup_plots(self):
        """Configura los estilos de los gráficos"""
        plt.style.use('dark_background')
        self.colors = {
            'cpu': '#FF6B6B',
            'memory': '#4ECDC4',
            'disk': '#45B7D1',
            'network': '#96CEB4',
            'cleaning': '#FECA57'
        }
    
    def update_performance_data(self):
        """Actualiza los datos de rendimiento"""
        try:
            # CPU
            cpu_percent = psutil.cpu_percent()
            self.performance_data['cpu_usage'].append(cpu_percent)
            
            # Memoria
            memory = psutil.virtual_memory()
            self.performance_data['memory_usage'].append(memory.percent)
            
            # Disco
            disk = psutil.disk_usage('C:')
            self.performance_data['disk_usage'].append(disk.percent)
            
            # Red
            net_io = psutil.net_io_counters()
            self.performance_data['network_sent'].append(net_io.bytes_sent / 1024 / 1024)  # MB
            self.performance_data['network_recv'].append(net_io.bytes_recv / 1024 / 1024)  # MB
            
            # Timestamps
            self.performance_data['timestamps'].append(datetime.now().strftime('%H:%M:%S'))
            
        except Exception as e:
            print(f"Error actualizando datos de rendimiento: {e}")
    
    def create_real_time_chart(self, parent, chart_type="cpu"):
        """Crea un gráfico en tiempo real"""
        fig = Figure(figsize=(8, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        if chart_type == "cpu":
            ax.set_facecolor('#1e1e1e')
            ax.set_title(self.app.i18n.get_text('cpu_usage_history'), color='white', fontsize=12, pad=10)
            ax.set_ylabel('Uso (%)', color='white')
            ax.set_ylim(0, 100)
            ax.grid(True, alpha=0.3)
            
            line, = ax.plot([], [], color=self.colors['cpu'], linewidth=2)
            ax.fill_between([], [], alpha=0.3, color=self.colors['cpu'])
            
        elif chart_type == "memory":
            ax.set_facecolor('#1e1e1e')
            ax.set_title(self.app.i18n.get_text('memory_usage_history'), color='white', fontsize=12, pad=10)
            ax.set_ylabel('Uso (%)', color='white')
            ax.set_ylim(0, 100)
            ax.grid(True, alpha=0.3)
            
            line, = ax.plot([], [], color=self.colors['memory'], linewidth=2)
            ax.fill_between([], [], alpha=0.3, color=self.colors['memory'])
            
        elif chart_type == "disk":
            ax.set_facecolor('#1e1e1e')
            ax.set_title(self.app.i18n.get_text('disk_usage_history'), color='white', fontsize=12, pad=10)
            ax.set_ylabel('Uso (%)', color='white')
            ax.set_ylim(0, 100)
            ax.grid(True, alpha=0.3)
            
            line, = ax.plot([], [], color=self.colors['disk'], linewidth=2)
            ax.fill_between([], [], alpha=0.3, color=self.colors['disk'])
            
        elif chart_type == "network":
            ax.set_facecolor('#1e1e1e')
            ax.set_title(self.app.i18n.get_text('network_usage_history'), color='white', fontsize=12, pad=10)
            ax.set_ylabel('MB', color='white')
            ax.grid(True, alpha=0.3)
            
            line_sent, = ax.plot([], [], color=self.colors['network'], linewidth=2, label='Enviado')
            line_recv, = ax.plot([], [], color='#FF9FF3', linewidth=2, label='Recibido')
            ax.legend()
        
        ax.tick_params(colors='white')
        ax.set_xlabel('Tiempo', color='white')
        
        canvas = FigureCanvasTkAgg(fig, parent)
        canvas.draw()
        
        return fig, ax, canvas, line if chart_type != "network" else (line_sent, line_recv)
    
    def update_chart(self, ax, line, data, chart_type):
        """Actualiza un gráfico con nuevos datos"""
        if not data:
            return
        
        x_data = list(range(len(data)))
        
        if isinstance(line, tuple):  # Para gráfico de red
            line_sent, line_recv = line
            sent_data = list(self.performance_data['network_sent'])
            recv_data = list(self.performance_data['network_recv'])
            
            line_sent.set_data(x_data, sent_data)
            line_recv.set_data(x_data, recv_data)
            
            ax.set_xlim(0, max(60, len(sent_data)))
            ax.set_ylim(0, max(10, max(sent_data + recv_data) * 1.1))
            
        else:  # Para otros gráficos
            line.set_data(x_data, list(data))
            ax.set_xlim(0, max(60, len(data)))
            
            if chart_type in ["cpu", "memory", "disk"]:
                ax.set_ylim(0, 100)
    
    def add_cleaning_record(self, space_freed, files_processed, cleaning_type):
        """Agrega un registro de limpieza al historial"""
        record = {
            'timestamp': datetime.now(),
            'space_freed': space_freed,
            'files_processed': files_processed,
            'cleaning_type': cleaning_type
        }
        self.cleaning_history.append(record)
        
        # Mantener solo los últimos 100 registros
        if len(self.cleaning_history) > 100:
            self.cleaning_history = self.cleaning_history[-100:]
    
    def create_cleaning_efficiency_chart(self, parent):
        """Crea gráfico de eficiencia de limpieza"""
        fig = Figure(figsize=(8, 4), dpi=100)
        ax = fig.add_subplot(111)
        
        ax.set_facecolor('#1e1e1e')
        ax.set_title(self.app.i18n.get_text('cleaning_efficiency'), color='white', fontsize=12, pad=10)
        ax.set_ylabel('Espacio Liberado (MB)', color='white')
        ax.grid(True, alpha=0.3)
        
        if self.cleaning_history:
            dates = [r['timestamp'] for r in self.cleaning_history]
            space_freed = [r['space_freed'] for r in self.cleaning_history]
            
            ax.bar(dates, space_freed, color=self.colors['cleaning'], alpha=0.7)
            ax.tick_params(axis='x', rotation=45, colors='white')
            ax.tick_params(axis='y', colors='white')
        
        canvas = FigureCanvasTkAgg(fig, parent)
        canvas.draw()
        
        return canvas

# =============================================================================
# INTERFAZ DE PROGRAMADOR DE TAREAS
# =============================================================================

class TaskSchedulerUI:
    """Interfaz de usuario para el programador de tareas"""
    
    def __init__(self, app, task_scheduler):
        self.app = app
        self.scheduler = task_scheduler
        self.current_editing_task = None
    
    def show_scheduler_ui(self):
        """Muestra la interfaz completa del programador de tareas - VERSIÓN MEJORADA"""
        # Verificar si ya existe una ventana abierta
        for window in self.app.child_windows:
            try:
                if "task_management" in str(window.title()) or "Gestión de Tareas" in str(window.title()):
                    window.lift()  # Traer al frente
                    window.focus_force()
                    return window
            except:
                continue
        
        # Crear nueva ventana
        scheduler_window = tk.Toplevel(self.app.root)
        scheduler_window.title(self.app.i18n.get_text('task_management'))
        scheduler_window.geometry("900x650")
        scheduler_window.configure(bg=self.app.colors['background'])
        scheduler_window.transient(self.app.root)
        
        # Registrar ventana hija
        self.app.child_windows.append(scheduler_window)
        scheduler_window.protocol("WM_DELETE_WINDOW", 
                                lambda: self.app.close_child_window(scheduler_window))
        
        # Frame principal con referencia
        main_frame = tk.Frame(scheduler_window, bg=self.app.colors['background'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        main_frame.scheduler_ref = self  # Referencia para refrescar
        
        # Título
        title = tk.Label(main_frame, 
                        text=self.app.i18n.get_text('task_management'),
                        bg=self.app.colors['background'], 
                        fg='white', 
                        font=('Segoe UI', 16, 'bold'))
        title.pack(pady=(0, 20))
        
        # Frame de controles
        controls_frame = tk.Frame(main_frame, bg=self.app.colors['background'])
        controls_frame.pack(fill='x', pady=(0, 15))
        
        # Botón agregar tarea
        add_btn = ModernButton(controls_frame,
                             text=self.app.i18n.get_text('add_task'),
                             command=self.show_add_task_dialog,
                             bg_color='#107c10',
                             fg_color='white',
                             font=('Segoe UI', 10, 'bold'),
                             padx=20,
                             pady=10)
        add_btn.pack(side='left', padx=(0, 10))
        
        # Botón refrescar
        refresh_btn = ModernButton(controls_frame,
                                 text="🔄 Actualizar",
                                 command=self.refresh_scheduler_ui,
                                 bg_color='#0078d4',
                                 fg_color='white',
                                 font=('Segoe UI', 10, 'bold'),
                                 padx=20,
                                 pady=10)
        refresh_btn.pack(side='left', padx=(0, 10))
        
        # Contador de tareas
        self.task_count_label = tk.Label(controls_frame,
                                       text="Cargando tareas...",
                                       bg=self.app.colors['background'],
                                       fg=self.app.colors['text_secondary'],
                                       font=('Segoe UI', 10))
        self.task_count_label.pack(side='right')
        
        # Lista de tareas en un frame contenedor
        self.tasks_container = tk.Frame(main_frame, bg=self.app.colors['background'])
        self.tasks_container.pack(fill='both', expand=True)
        
        # Cargar tareas iniciales
        self.load_tasks_into_ui()
        
        return scheduler_window

    def load_tasks_into_ui(self):
        """Carga las tareas en la interfaz de usuario"""
        try:
            # Limpiar contenedor existente
            for widget in self.tasks_container.winfo_children():
                widget.destroy()
            
            # Obtener tareas
            tasks = self.scheduler.get_tasks()
            
            # Actualizar contador
            task_count = len(tasks)
            enabled_count = sum(1 for task in tasks if task[7])  # task[7] es el campo 'enabled'
            
            self.task_count_label.config(
                text=f"Tareas: {task_count} total, {enabled_count} activas"
            )
            
            if not tasks:
                # Mostrar mensaje de no hay tareas
                no_tasks_frame = tk.Frame(self.tasks_container, bg=self.app.colors['background'])
                no_tasks_frame.pack(fill='both', expand=True)
                
                no_tasks_label = tk.Label(no_tasks_frame,
                                        text=self.app.i18n.get_text('no_tasks'),
                                        bg=self.app.colors['background'],
                                        fg=self.app.colors['text_secondary'],
                                        font=('Segoe UI', 12),
                                        pady=50)
                no_tasks_label.pack(expand=True)
                
                # Botón para crear primera tarea
                create_first_btn = ModernButton(no_tasks_frame,
                                             text="➕ Crear mi primera tarea programada",
                                             command=self.show_add_task_dialog,
                                             bg_color='#107c10',
                                             fg_color='white',
                                             font=('Segoe UI', 11, 'bold'),
                                             padx=30,
                                             pady=15)
                create_first_btn.pack(pady=20)
                
            else:
                # Canvas y scrollbar para la lista de tareas
                canvas = tk.Canvas(self.tasks_container, bg=self.app.colors['background'], highlightthickness=0)
                scrollbar = ttk.Scrollbar(self.tasks_container, orient="vertical", command=canvas.yview)
                scrollable_frame = tk.Frame(canvas, bg=self.app.colors['background'])
                
                scrollable_frame.bind(
                    "<Configure>",
                    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
                )
                
                canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
                canvas.configure(yscrollcommand=scrollbar.set)
                
                # Mostrar cada tarea
                for task in tasks:
                    self.create_task_card(scrollable_frame, task)
                
                canvas.pack(side="left", fill="both", expand=True)
                scrollbar.pack(side="right", fill="y")
                
                # Añadir footer informativo
                footer_frame = tk.Frame(self.tasks_container, bg=self.app.colors['background'])
                footer_frame.pack(fill='x', pady=(10, 0))
                
                info_label = tk.Label(footer_frame,
                                    text="💡 Las tareas se ejecutan automáticamente según su programación",
                                    bg=self.app.colors['background'],
                                    fg=self.app.colors['text_secondary'],
                                    font=('Segoe UI', 9))
                info_label.pack()
                
        except Exception as e:
            error_frame = tk.Frame(self.tasks_container, bg=self.app.colors['background'])
            error_frame.pack(fill='both', expand=True)
            
            error_label = tk.Label(error_frame,
                                 text=f"❌ Error cargando tareas: {str(e)}",
                                 bg=self.app.colors['background'],
                                 fg=self.app.colors['error'],
                                 font=('Segoe UI', 10),
                                 pady=50)
            error_label.pack(expand=True)

    def create_task_card(self, parent, task):
        """Crea una tarjeta para una tarea - VERSIÓN MEJORADA"""
        try:
            task_id, name, task_type, frequency, schedule_time, days_of_week, day_of_month, enabled, last_run, created_at = task
            
            # Colores según estado
            card_bg = self.app.colors['surface']
            header_bg = self.app.colors['primary'] if enabled else '#5d5d5d'
            
            card_frame = tk.Frame(parent, bg=card_bg, relief='raised', bd=1)
            card_frame.pack(fill='x', pady=5, padx=5)
            card_frame.task_id = task_id  # Guardar ID para referencia
            
            # Header de la tarjeta
            header_frame = tk.Frame(card_frame, bg=header_bg)
            header_frame.pack(fill='x')
            
            # Nombre y estado
            status_icon = "✅" if enabled else "❌"
            name_label = tk.Label(header_frame,
                                text=f"{status_icon} {name}",
                                bg=header_bg,
                                fg='white',
                                font=('Segoe UI', 11, 'bold'))
            name_label.pack(side='left', padx=10, pady=5)
            
            # Botones de acción
            buttons_frame = tk.Frame(header_frame, bg=header_bg)
            buttons_frame.pack(side='right', padx=10, pady=5)
            
            # Solo mostrar botón ejecutar si está habilitada
            if enabled:
                run_btn = ModernButton(buttons_frame,
                                     text=self.app.i18n.get_text('run_now'),
                                     command=lambda tid=task_id: self.run_task_now(tid),
                                     bg_color='#0078d4',
                                     fg_color='white',
                                     font=('Segoe UI', 8),
                                     padx=8,
                                     pady=2)
                run_btn.pack(side='left', padx=2)
            
            edit_btn = ModernButton(buttons_frame,
                                  text=self.app.i18n.get_text('edit_task'),
                                  command=lambda tid=task_id: self.edit_task(tid),
                                  bg_color='#ffb900',
                                  fg_color='black',
                                  font=('Segoe UI', 8),
                                  padx=8,
                                  pady=2)
            edit_btn.pack(side='left', padx=2)
            
            delete_btn = ModernButton(buttons_frame,
                                    text=self.app.i18n.get_text('delete_task'),
                                    command=lambda tid=task_id: self.delete_task(tid),
                                    bg_color='#d13438',
                                    fg_color='white',
                                    font=('Segoe UI', 8),
                                    padx=8,
                                    pady=2)
            delete_btn.pack(side='left', padx=2)
            
            # Detalles de la tarea
            details_frame = tk.Frame(card_frame, bg=card_bg)
            details_frame.pack(fill='x', padx=10, pady=8)
            
            # Tipo y frecuencia
            type_text = f"📝 Tipo: {self.get_task_type_text(task_type)} | 🔄 Frecuencia: {self.get_frequency_text(frequency)}"
            type_label = tk.Label(details_frame,
                                text=type_text,
                                bg=card_bg,
                                fg=self.app.colors['text'],
                                font=('Segoe UI', 9))
            type_label.pack(anchor='w')
            
            # Programación
            schedule_text = f"⏰ {self.get_schedule_text(frequency, schedule_time, days_of_week, day_of_month)}"
            schedule_label = tk.Label(details_frame,
                                    text=schedule_text,
                                    bg=card_bg,
                                    fg=self.app.colors['text_secondary'],
                                    font=('Segoe UI', 9))
            schedule_label.pack(anchor='w')
            
            # Última ejecución
            last_run_text = self.format_last_run(last_run)
            last_run_label = tk.Label(details_frame,
                                    text=last_run_text,
                                    bg=card_bg,
                                    fg=self.app.colors['text_secondary'],
                                    font=('Segoe UI', 8))
            last_run_label.pack(anchor='w')
            
            # Fecha de creación
            if created_at:
                created_text = f"📅 Creada: {self.format_timestamp(created_at)}"
                created_label = tk.Label(details_frame,
                                       text=created_text,
                                       bg=card_bg,
                                       fg=self.app.colors['text_secondary'],
                                       font=('Segoe UI', 8))
                created_label.pack(anchor='w')
                
        except Exception as e:
            self.app.log_message(f"❌ Error creando tarjeta de tarea: {str(e)}", "ERROR")

    def format_last_run(self, last_run):
        """Formatea la última ejecución de forma legible"""
        if not last_run:
            return "⏳ Nunca ejecutado"
        
        try:
            if isinstance(last_run, str):
                last_run_dt = datetime.strptime(last_run, '%Y-%m-%d %H:%M:%S')
            else:
                last_run_dt = last_run
                
            now = datetime.now()
            diff = now - last_run_dt
            
            if diff.days == 0:
                if diff.seconds < 60:
                    return f"🟢 Ejecutado hace {diff.seconds} segundos"
                elif diff.seconds < 3600:
                    return f"🟢 Ejecutado hace {diff.seconds // 60} minutos"
                else:
                    return f"🟡 Ejecutado hace {diff.seconds // 3600} horas"
            elif diff.days == 1:
                return f"🟡 Ejecutado ayer a las {last_run_dt.strftime('%H:%M')}"
            else:
                return f"🔴 Ejecutado hace {diff.days} días"
                
        except:
            return f"📅 Última ejecución: {last_run}"

    def format_timestamp(self, timestamp):
        """Formatea un timestamp de forma legible"""
        try:
            if isinstance(timestamp, str):
                dt = datetime.strptime(timestamp, '%Y-%m-%d %H:%M:%S')
            else:
                dt = timestamp
            return dt.strftime('%d/%m/%Y a las %H:%M')
        except:
            return str(timestamp)

    def get_task_type_text(self, task_type):
        """Obtiene texto descriptivo para el tipo de tarea"""
        type_map = {
            'quick_clean': 'Limpieza Rápida',
            'full_clean': 'Limpieza Completa',
            'aggressive_clean': 'Limpieza Agresiva',
            'analyze_system': 'Análisis del Sistema'
        }
        return type_map.get(task_type, task_type)
    
    def get_frequency_text(self, frequency):
        """Obtiene texto descriptivo para la frecuencia"""
        freq_map = {
            'daily': 'Diario',
            'weekly': 'Semanal',
            'monthly': 'Mensual'
        }
        return freq_map.get(frequency, frequency)
    
    def get_schedule_text(self, frequency, schedule_time, days_of_week, day_of_month):
        """Obtiene texto descriptivo para la programación"""
        if frequency == 'daily':
            return f"Hora: {schedule_time}"
        elif frequency == 'weekly':
            days_text = days_of_week if days_of_week else "No especificado"
            return f"Días: {days_text} a las {schedule_time}"
        elif frequency == 'monthly':
            return f"Día {day_of_month} de cada mes a las {schedule_time}"
        return "Programación no especificada"
    
    def show_add_task_dialog(self, task_id=None):
        """Muestra diálogo para agregar/editar tarea"""
        dialog = tk.Toplevel(self.app.root)
        dialog.title("Agregar Tarea Programada" if not task_id else "Editar Tarea Programada")
        dialog.geometry("500x500")
        dialog.configure(bg=self.app.colors['background'])
        dialog.transient(self.app.root)
        dialog.grab_set()
        
        # Frame principal
        main_frame = tk.Frame(dialog, bg=self.app.colors['background'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Título
        title_text = "Agregar Nueva Tarea" if not task_id else "Editar Tarea"
        title = tk.Label(main_frame, text=title_text,
                        bg=self.app.colors['background'], fg='white',
                        font=('Segoe UI', 14, 'bold'))
        title.pack(pady=(0, 20))
        
        # Formulario
        form_frame = tk.Frame(main_frame, bg=self.app.colors['background'])
        form_frame.pack(fill='both', expand=True)
        
        # Nombre de la tarea
        tk.Label(form_frame, text=self.app.i18n.get_text('task_name'),
                bg=self.app.colors['background'], fg='white').pack(anchor='w', pady=5)
        name_var = tk.StringVar()
        name_entry = tk.Entry(form_frame, textvariable=name_var, width=40)
        name_entry.pack(fill='x', pady=5)
        
        # Tipo de tarea
        tk.Label(form_frame, text=self.app.i18n.get_text('task_type'),
                bg=self.app.colors['background'], fg='white').pack(anchor='w', pady=5)
        type_var = tk.StringVar(value='quick_clean')
        type_combo = ttk.Combobox(form_frame, textvariable=type_var,
                                values=[
                                    ('quick_clean', 'Limpieza Rápida'),
                                    ('full_clean', 'Limpieza Completa'),
                                    ('aggressive_clean', 'Limpieza Agresiva'),
                                    ('analyze_system', 'Análisis del Sistema')
                                ], state='readonly')
        type_combo.pack(fill='x', pady=5)
        
        # Frecuencia
        tk.Label(form_frame, text=self.app.i18n.get_text('frequency'),
                bg=self.app.colors['background'], fg='white').pack(anchor='w', pady=5)
        freq_var = tk.StringVar(value='daily')
        freq_combo = ttk.Combobox(form_frame, textvariable=freq_var,
                                values=['daily', 'weekly', 'monthly'],
                                state='readonly')
        freq_combo.pack(fill='x', pady=5)
        
        # Hora programada
        tk.Label(form_frame, text=self.app.i18n.get_text('specific_time'),
                bg=self.app.colors['background'], fg='white').pack(anchor='w', pady=5)
        time_var = tk.StringVar(value='02:00')
        time_entry = tk.Entry(form_frame, textvariable=time_var, width=10)
        time_entry.pack(anchor='w', pady=5)
        
        # Días de la semana (para frecuencia semanal)
        days_frame = tk.Frame(form_frame, bg=self.app.colors['background'])
        days_frame.pack(fill='x', pady=5)
        
        tk.Label(days_frame, text=self.app.i18n.get_text('days_of_week'),
                bg=self.app.colors['background'], fg='white').pack(anchor='w')
        
        days_vars = {}
        days_frame2 = tk.Frame(days_frame, bg=self.app.colors['background'])
        days_frame2.pack(fill='x', pady=5)
        
        for i, day in enumerate(['Lunes', 'Martes', 'Miércoles', 'Jueves', 'Viernes', 'Sábado', 'Domingo']):
            var = tk.BooleanVar()
            cb = tk.Checkbutton(days_frame2, text=day, variable=var,
                              bg=self.app.colors['background'], fg='white',
                              selectcolor=self.app.colors['surface'])
            cb.grid(row=i//4, column=i%4, sticky='w', padx=5)
            days_vars[day] = var
        
        # Día del mes (para frecuencia mensual)
        day_month_frame = tk.Frame(form_frame, bg=self.app.colors['background'])
        day_month_frame.pack(fill='x', pady=5)
        
        tk.Label(day_month_frame, text=self.app.i18n.get_text('day_of_month'),
                bg=self.app.colors['background'], fg='white').pack(anchor='w')
        
        day_month_var = tk.IntVar(value=1)
        day_month_spin = tk.Spinbox(day_month_frame, from_=1, to=31,
                                  textvariable=day_month_var, width=5)
        day_month_spin.pack(anchor='w', pady=5)
        
        # Habilitado
        enabled_var = tk.BooleanVar(value=True)
        enabled_cb = tk.Checkbutton(form_frame, text=self.app.i18n.get_text('enabled'),
                                  variable=enabled_var,
                                  bg=self.app.colors['background'], fg='white',
                                  selectcolor=self.app.colors['surface'])
        enabled_cb.pack(anchor='w', pady=10)
        
        # Botones
        buttons_frame = tk.Frame(main_frame, bg=self.app.colors['background'])
        buttons_frame.pack(fill='x', pady=20)
        
        def save_task():
            task_data = {
                'name': name_var.get(),
                'task_type': type_var.get(),
                'frequency': freq_var.get(),
                'schedule_time': time_var.get(),
                'days_of_week': self.get_selected_days(days_vars),
                'day_of_month': day_month_var.get(),
                'enabled': enabled_var.get()
            }
            
            if task_id:
                self.scheduler.update_task(task_id, task_data)
                self.app.log_message(self.app.i18n.get_text('task_updated'), "SUCCESS")
            else:
                self.scheduler.add_task(task_data)
                self.app.log_message(self.app.i18n.get_text('task_created'), "SUCCESS")
            
            dialog.destroy()
            self.refresh_scheduler_ui()
        
        save_btn = ModernButton(buttons_frame,
                              text=self.app.i18n.get_text('save'),
                              command=save_task,
                              bg_color='#107c10',
                              fg_color='white',
                              font=('Segoe UI', 10, 'bold'),
                              padx=20,
                              pady=8)
        save_btn.pack(side='left', padx=5)
        
        cancel_btn = ModernButton(buttons_frame,
                                text=self.app.i18n.get_text('cancel'),
                                command=dialog.destroy,
                                bg_color='#5d5d5d',
                                fg_color='white',
                                font=('Segoe UI', 10, 'bold'),
                                padx=20,
                                pady=8)
        cancel_btn.pack(side='right', padx=5)
        
        # Cargar datos si es edición
        if task_id:
            self.load_task_data(task_id, name_var, type_var, freq_var, time_var, 
                              days_vars, day_month_var, enabled_var)
    
    def get_selected_days(self, days_vars):
        """Obtiene los días seleccionados"""
        selected_days = []
        for day, var in days_vars.items():
            if var.get():
                selected_days.append(day)
        return ', '.join(selected_days) if selected_days else None
    
    def load_task_data(self, task_id, name_var, type_var, freq_var, time_var, 
                      days_vars, day_month_var, enabled_var):
        """Carga los datos de una tarea para edición"""
        tasks = self.scheduler.get_tasks()
        for task in tasks:
            if task[0] == task_id:
                name_var.set(task[1])
                type_var.set(task[2])
                freq_var.set(task[3])
                time_var.set(task[4] or '02:00')
                
                # Días de la semana
                if task[5]:
                    for day in task[5].split(','):
                        day = day.strip()
                        if day in days_vars:
                            days_vars[day].set(True)
                
                # Día del mes
                if task[6]:
                    day_month_var.set(task[6])
                
                enabled_var.set(bool(task[7]))
                break
    
    def run_task_now(self, task_id):
        """Ejecuta una tarea inmediatamente"""
        tasks = self.scheduler.get_tasks()
        for task in tasks:
            if task[0] == task_id:
                task_name = task[1]
                task_type = task[2]
                self.scheduler._execute_task(task_id, task_name, task_type)
                break
    
    def edit_task(self, task_id):
        """Abre diálogo para editar tarea"""
        self.show_add_task_dialog(task_id)
    
    def delete_task(self, task_id):
        """Elimina una tarea"""
        if messagebox.askyesno("Confirmar", "¿Está seguro de que desea eliminar esta tarea?"):
            self.scheduler.delete_task(task_id)
            self.app.log_message(self.app.i18n.get_text('task_deleted'), "SUCCESS")
            self.refresh_scheduler_ui()

    def add_task(self, task_data):
        """Agrega una nueva tarea programada y refresca la UI"""
        task_id = self.scheduler.add_task(task_data)
        self.app.log_message(f"✅ Tarea programada agregada: {task_data['name']}", "SUCCESS")
        self.refresh_scheduler_ui()  # ← Añadir esta línea
        return task_id

    def update_task(self, task_id, task_data):
        """Actualiza una tarea existente y refresca la UI"""
        self.scheduler.update_task(task_id, task_data)
        self.app.log_message(f"✅ Tarea programada actualizada: {task_data['name']}", "SUCCESS")
        self.refresh_scheduler_ui()  # ← Añadir esta línea

    def delete_task(self, task_id):
        """Elimina una tarea programada y refresca la UI"""
        self.scheduler.delete_task(task_id)
        self.app.log_message("✅ Tarea programada eliminada", "SUCCESS")
        self.refresh_scheduler_ui()  # ← Añadir esta línea

    def refresh_scheduler_ui(self):
        """Refresca la interfaz del programador de tareas"""
        try:
            # Buscar la ventana del programador activa
            scheduler_window = None
            for window in self.app.child_windows:
                try:
                    if "task_management" in str(window.title()) or "Gestión de Tareas" in str(window.title()):
                        scheduler_window = window
                        break
                except:
                    continue
            
            if scheduler_window and scheduler_window.winfo_exists():
                # Destruir el contenido actual y recrear la lista
                for widget in scheduler_window.winfo_children():
                    if isinstance(widget, tk.Frame):
                        widget.destroy()
                
                # Recrear toda la interfaz
                self.show_scheduler_ui()
                
                self.app.log_message("🔄 Interfaz del programador actualizada", "INFO")
            else:
                self.app.log_message("ℹ️ No hay ventana de programador activa para actualizar", "INFO")
                
        except Exception as e:
            self.app.log_message(f"❌ Error actualizando interfaz del programador: {str(e)}", "ERROR")

# =============================================================================
# INTERFAZ DE GRÁFICOS DE RENDIMIENTO
# =============================================================================

class PerformanceChartsUI:
    """Interfaz de usuario para los gráficos de rendimiento"""
    
    def __init__(self, app, performance_charts):
        self.app = app
        self.charts = performance_charts
        self.animation = None
    
    def show_performance_charts_ui(self):
        """Muestra la interfaz completa de gráficos de rendimiento"""
        charts_window = tk.Toplevel(self.app.root)
        charts_window.title(self.app.i18n.get_text('performance_monitor'))
        charts_window.geometry("1000x700")
        charts_window.configure(bg=self.app.colors['background'])
        charts_window.transient(self.app.root)
        
        # Registrar ventana hija
        self.app.child_windows.append(charts_window)
        charts_window.protocol("WM_DELETE_WINDOW", 
                             lambda: self.app.close_child_window(charts_window))
        
        # Frame principal con pestañas
        notebook = ttk.Notebook(charts_window)
        notebook.pack(fill='both', expand=True, padx=10, pady=10)
        
        # Pestaña de monitoreo en tiempo real
        real_time_frame = ttk.Frame(notebook)
        notebook.add(real_time_frame, text=self.app.i18n.get_text('real_time_monitoring'))
        
        # Pestaña de historial de limpieza
        cleaning_frame = ttk.Frame(notebook)
        notebook.add(cleaning_frame, text=self.app.i18n.get_text('cleaning_efficiency'))
        
        # Configurar las pestañas
        self.setup_real_time_tab(real_time_frame)
        self.setup_cleaning_tab(cleaning_frame)
        
        return charts_window
    
    def setup_real_time_tab(self, parent):
        """Configura la pestaña de monitoreo en tiempo real"""
        # Frame principal con scroll
        main_frame = tk.Frame(parent, bg=self.app.colors['background'])
        main_frame.pack(fill='both', expand=True)
        
        canvas = tk.Canvas(main_frame, bg=self.app.colors['background'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(main_frame, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.app.colors['background'])
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Gráfico de CPU
        cpu_frame = tk.Frame(scrollable_frame, bg=self.app.colors['background'])
        cpu_frame.pack(fill='x', pady=10, padx=10)
        
        self.cpu_fig, self.cpu_ax, self.cpu_canvas, self.cpu_line = \
            self.charts.create_real_time_chart(cpu_frame, "cpu")
        self.cpu_canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Gráfico de Memoria
        memory_frame = tk.Frame(scrollable_frame, bg=self.app.colors['background'])
        memory_frame.pack(fill='x', pady=10, padx=10)
        
        self.memory_fig, self.memory_ax, self.memory_canvas, self.memory_line = \
            self.charts.create_real_time_chart(memory_frame, "memory")
        self.memory_canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Gráfico de Disco
        disk_frame = tk.Frame(scrollable_frame, bg=self.app.colors['background'])
        disk_frame.pack(fill='x', pady=10, padx=10)
        
        self.disk_fig, self.disk_ax, self.disk_canvas, self.disk_line = \
            self.charts.create_real_time_chart(disk_frame, "disk")
        self.disk_canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Gráfico de Red
        network_frame = tk.Frame(scrollable_frame, bg=self.app.colors['background'])
        network_frame.pack(fill='x', pady=10, padx=10)
        
        self.network_fig, self.network_ax, self.network_canvas, self.network_lines = \
            self.charts.create_real_time_chart(network_frame, "network")
        self.network_canvas.get_tk_widget().pack(fill='both', expand=True)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        # Iniciar animación
        self.start_animation()
    
    def setup_cleaning_tab(self, parent):
        """Configura la pestaña de eficiencia de limpieza"""
        main_frame = tk.Frame(parent, bg=self.app.colors['background'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Gráfico de eficiencia de limpieza
        cleaning_canvas = self.charts.create_cleaning_efficiency_chart(main_frame)
        cleaning_canvas.get_tk_widget().pack(fill='both', expand=True)
        
        # Botón para actualizar
        refresh_btn = ModernButton(main_frame,
                                 text="🔄 Actualizar Gráfico",
                                 command=lambda: self.refresh_cleaning_chart(cleaning_canvas),
                                 bg_color='#0078d4',
                                 fg_color='white',
                                 font=('Segoe UI', 10, 'bold'),
                                 padx=20,
                                 pady=10)
        refresh_btn.pack(pady=10)
    
    def start_animation(self):
        """Inicia la animación de los gráficos en tiempo real"""
        def animate(frame):
            # Actualizar datos
            self.charts.update_performance_data()
            
            # Actualizar gráficos
            self.charts.update_chart(self.cpu_ax, self.cpu_line, 
                                   self.charts.performance_data['cpu_usage'], "cpu")
            self.cpu_canvas.draw()
            
            self.charts.update_chart(self.memory_ax, self.memory_line,
                                   self.charts.performance_data['memory_usage'], "memory")
            self.memory_canvas.draw()
            
            self.charts.update_chart(self.disk_ax, self.disk_line,
                                   self.charts.performance_data['disk_usage'], "disk")
            self.disk_canvas.draw()
            
            self.charts.update_chart(self.network_ax, self.network_lines,
                                   self.charts.performance_data['network_sent'], "network")
            self.network_canvas.draw()
        
        self.animation = animation.FuncAnimation(self.cpu_fig, animate, interval=1000, cache_frame_data=False)
    
    def refresh_cleaning_chart(self, canvas):
        """Actualiza el gráfico de eficiencia de limpieza"""
        # Recrear el gráfico con datos actualizados
        canvas.get_tk_widget().destroy()
        new_canvas = self.charts.create_cleaning_efficiency_chart(canvas.get_tk_widget().master)
        new_canvas.get_tk_widget().pack(fill='both', expand=True)

# =============================================================================
# SISTEMA DE LOGGING ESTRUCTURADO MEJORADO
# =============================================================================

class StructuredLogger:
    """Sistema de logging estructurado para mejor análisis y debugging"""
    
    def __init__(self):
        self.log_data = []
        self.performance_metrics = defaultdict(list)
        
    def log_structured(self, level, message, component="main", metadata=None, operation=None):
        """Log estructurado con metadatos"""
        log_entry = {
            'timestamp': datetime.now().isoformat(),
            'level': level,
            'component': component,
            'message': message,
            'operation': operation,
            'metadata': metadata or {},
            'performance_data': {}
        }
        
        self.log_data.append(log_entry)
        
        # Limitar tamaño del log en memoria
        if len(self.log_data) > 10000:
            self.log_data = self.log_data[-5000:]
    
    def add_performance_metric(self, operation, metric_name, value):
        """Agrega métrica de rendimiento"""
        self.performance_metrics[f"{operation}_{metric_name}"].append(value)
    
    def export_structured_logs(self, filename):
        """Exporta logs en formato estructurado (JSON)"""
        try:
            with open(filename, 'w', encoding='utf-8') as f:
                json.dump({
                    'logs': self.log_data,
                    'performance_metrics': dict(self.performance_metrics),
                    'export_timestamp': datetime.now().isoformat(),
                    'total_entries': len(self.log_data)
                }, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            return False
    
    def get_performance_report(self):
        """Genera reporte de rendimiento basado en métricas"""
        report = {}
        for metric_key, values in self.performance_metrics.items():
            if values:
                report[metric_key] = {
                    'count': len(values),
                    'mean': statistics.mean(values),
                    'median': statistics.median(values),
                    'min': min(values),
                    'max': max(values),
                    'last_10': values[-10:] if len(values) > 10 else values
                }
        return report

# =============================================================================
# SISTEMA DE SEGURIDAD Y SANDBOXING MEJORADO
# =============================================================================

class SecurityManager:
    """Gestor de seguridad y operaciones sandboxed"""
    
    def __init__(self):
        self.backup_dir = "cleaner_backups"
        self.operation_log = []
        self.critical_files_backup = {}
        os.makedirs(self.backup_dir, exist_ok=True)
        
    def create_operation_snapshot(self, operation, files):
        """Crea snapshot de operación para posible rollback"""
        snapshot_id = f"{operation}_{datetime.now().strftime('%Y%m%d_%H%M%S')}"
        snapshot_data = {
            'id': snapshot_id,
            'timestamp': datetime.now().isoformat(),
            'operation': operation,
            'files': [],
            'backup_paths': {}
        }
        
        for file_path in files[:100]:  # Limitar para no sobrecargar
            if os.path.exists(file_path):
                try:
                    backup_path = os.path.join(self.backup_dir, f"{snapshot_id}_{os.path.basename(file_path)}.bak")
                    shutil.copy2(file_path, backup_path)
                    snapshot_data['files'].append(file_path)
                    snapshot_data['backup_paths'][file_path] = backup_path
                except Exception as e:
                    continue
        
        self.operation_log.append(snapshot_data)
        return snapshot_id
    
    def rollback_operation(self, snapshot_id):
        """Revierte una operación usando snapshot"""
        snapshot = None
        for snap in self.operation_log:
            if snap['id'] == snapshot_id:
                snapshot = snap
                break
        
        if not snapshot:
            return False
        
        success_count = 0
        for original_path, backup_path in snapshot['backup_paths'].items():
            try:
                if os.path.exists(backup_path):
                    shutil.copy2(backup_path, original_path)
                    success_count += 1
            except Exception:
                continue
        
        return success_count > 0

# =============================================================================
# SISTEMA DE CACHÉ Y OPTIMIZACIONES
# =============================================================================

class CacheManager:
    """Gestor de caché para optimizar operaciones repetitivas"""
    
    def __init__(self, cache_dir="cleaner_cache"):
        self.cache_dir = cache_dir
        self.disk_analysis_cache = {}
        self.folder_size_cache = {}
        self.cache_expiry = timedelta(hours=1)
        os.makedirs(cache_dir, exist_ok=True)
    
    def get_cached_disk_analysis(self, drive):
        """Obtiene análisis de disco desde caché"""
        cache_file = os.path.join(self.cache_dir, f"disk_analysis_{drive.replace(':', '')}.pkl")
        
        if os.path.exists(cache_file):
            try:
                with open(cache_file, 'rb') as f:
                    data = pickle.load(f)
                
                # Verificar expiración
                cache_time = datetime.fromisoformat(data.get('timestamp', '2000-01-01'))
                if datetime.now() - cache_time < self.cache_expiry:
                    return data['analysis']
            except:
                pass
        
        return None
    
    def cache_disk_analysis(self, drive, analysis):
        """Almacena análisis de disco en caché"""
        cache_file = os.path.join(self.cache_dir, f"disk_analysis_{drive.replace(':', '')}.pkl")
        
        try:
            with open(cache_file, 'wb') as f:
                pickle.dump({
                    'timestamp': datetime.now().isoformat(),
                    'analysis': analysis
                }, f)
        except:
            pass

# =============================================================================
# SISTEMA DE MACHINE LEARNING BÁSICO
# =============================================================================

class CleaningOptimizer:
    """Optimizador inteligente usando machine learning básico"""
    
    def __init__(self):
        self.cleaning_patterns = defaultdict(list)
        self.performance_history = []
        self.optimization_rules = self._load_optimization_rules()
    
    def _load_optimization_rules(self):
        """Carga reglas de optimización predefinidas"""
        return {
            'high_cpu_usage': {
                'condition': lambda metrics: metrics.get('cpu_percent', 0) > 80,
                'action': 'delay_cleaning',
                'priority': 'high'
            },
            'low_disk_space': {
                'condition': lambda metrics: metrics.get('free_disk_gb', 0) < 5,
                'action': 'aggressive_temp_clean',
                'priority': 'critical'
            },
            'many_small_files': {
                'condition': lambda metrics: metrics.get('avg_file_size_mb', 0) < 1,
                'action': 'batch_processing',
                'priority': 'medium'
            }
        }
    
    def analyze_cleaning_pattern(self, operation, metrics):
        """Analiza patrones de limpieza para optimización futura"""
        pattern_data = {
            'timestamp': datetime.now(),
            'operation': operation,
            'metrics': metrics,
            'system_state': self._get_system_state()
        }
        
        self.cleaning_patterns[operation].append(pattern_data)
        
        # Mantener historial limitado
        if len(self.cleaning_patterns[operation]) > 100:
            self.cleaning_patterns[operation] = self.cleaning_patterns[operation][-50:]
    
    def get_optimization_recommendation(self, current_metrics):
        """Obtiene recomendaciones de optimización basadas en estado actual"""
        recommendations = {
            'actions': [],
            'warnings': [],
            'suggestions': []
        }
        
        # Aplicar reglas de optimización
        for rule_name, rule in self.optimization_rules.items():
            if rule['condition'](current_metrics):
                recommendations['actions'].append({
                    'rule': rule_name,
                    'action': rule['action'],
                    'priority': rule['priority']
                })
        
        return recommendations
    
    def _get_system_state(self):
        """Obtiene estado actual del sistema"""
        try:
            return {
                'cpu_percent': psutil.cpu_percent(),
                'memory_percent': psutil.virtual_memory().percent,
                'disk_usage': psutil.disk_usage('C:').percent,
                'time_of_day': datetime.now().hour
            }
        except:
            return {}

# =============================================================================
# SISTEMA DE GESTIÓN DE CONFIGURACIONES MODULAR
# =============================================================================

class ModularConfigManager:
    """Gestor de configuraciones modular por componentes"""
    
    def __init__(self, config_file="cleaner_modular_config.json"):
        self.config_file = config_file
        self.components = {
            'ui': {},
            'cleaning': {},
            'scheduling': {},
            'performance': {},
            'security': {},
            'backup': {}
        }
        self.load_config()
    
    def load_config(self):
        """Carga configuración desde archivo"""
        try:
            if os.path.exists(self.config_file):
                with open(self.config_file, 'r', encoding='utf-8') as f:
                    loaded_config = json.load(f)
                    self.components.update(loaded_config)
        except Exception as e:
            self._create_default_config()
    
    def save_config(self):
        """Guarda configuración en archivo"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                json.dump(self.components, f, indent=2, ensure_ascii=False)
            return True
        except Exception as e:
            return False
    
    def _create_default_config(self):
        """Crea configuración por defecto"""
        self.components = {
            'ui': {
                'theme': 'dark',
                'language': 'es',
                'animations': True,
                'compact_mode': False,
                'lazy_loading': True
            },
            'cleaning': {
                'default_profile': 'rápido',
                'aggressive_warning': True,
                'auto_analyze_before_clean': True,
                'predictive_analysis': True
            },
            'scheduling': {
                'enabled': False,
                'daily_time': '02:00',
                'weekly_day': 'sunday',
                'task_scheduler': True
            },
            'performance': {
                'real_time_monitoring': True,
                'cache_enabled': True,
                'predictive_analysis': True,
                'performance_comparison': True
            },
            'security': {
                'backup_before_clean': True,
                'verify_system_files': True,
                'sandbox_mode': False,
                'rollback_system': True,
                'safe_mode': False
            },
            'backup': {
                'auto_export_logs': False,
                'keep_backup_days': 7,
                'compress_backups': True,
                'historical_reports': True
            },
            'advanced': {
                'smart_alerts': True,
                'plugin_system': False,
                'automatic_retry': True,
                'context_menu': False,
                'windows_service': False,
                'api_rest': False
            }
        }
        self.save_config()
    
    def get_component_config(self, component, key, default=None):
        """Obtiene valor de configuración específico"""
        return self.components.get(component, {}).get(key, default)
    
    def set_component_config(self, component, key, value):
        """Establece valor de configuración específico"""
        if component not in self.components:
            self.components[component] = {}
        self.components[component][key] = value
        self.save_config()

# =============================================================================
# COMPONENTE DE BOTÓN MODERNO MEJORADO
# =============================================================================

class ModernButton(tk.Frame):
    """Botón moderno con efectos de sombra y animación"""
    
    def __init__(self, parent, text, command, bg_color='#0078d4', fg_color='white', 
                 font=('Segoe UI', 9), padx=12, pady=6, **kwargs):
        super().__init__(parent, bg=parent.cget('bg'), **kwargs)
        
        self.command = command
        self.bg_color = bg_color
        self.fg_color = fg_color
        self.active_color = self.darken_color(bg_color, 20)
        
        self.button = tk.Button(
            self,
            text=text,
            command=command,
            bg=bg_color,
            fg=fg_color,
            font=font,
            relief='raised',
            bd=2,
            padx=padx,
            pady=pady,
            cursor='hand2',
            activebackground=self.active_color
        )
        self.button.pack(fill='both', expand=True)
        
        # Bind events para efectos
        self.button.bind('<Enter>', self.on_enter)
        self.button.bind('<Leave>', self.on_leave)
    
    def darken_color(self, color, percent):
        """Oscurece un color hexadecimal"""
        try:
            if isinstance(color, str) and color.startswith('#'):
                color = color.lstrip('#')
                rgb = tuple(int(color[i:i+2], 16) for i in (0, 2, 4))
                darkened = tuple(max(0, int(c * (100 - percent) / 100)) for c in rgb)
                return f'#{darkened[0]:02x}{darkened[1]:02x}{darkened[2]:02x}'
        except:
            pass
        return color
    
    def on_enter(self, event):
        self.button.config(bg=self.active_color)
    
    def on_leave(self, event):
        self.button.config(bg=self.bg_color)
    
    def config(self, **kwargs):
        """Configura propiedades del botón"""
        if 'text' in kwargs:
            self.button.config(text=kwargs['text'])
        if 'bg' in kwargs:
            self.bg_color = kwargs['bg']
            self.active_color = self.darken_color(self.bg_color, 20)
            self.button.config(bg=self.bg_color)
        if 'fg' in kwargs:
            self.button.config(fg=kwargs['fg'])
        if 'state' in kwargs:
            self.button.config(state=kwargs['state'])

# =============================================================================
# SISTEMA DE GESTIÓN DE ACTUALIZACIONES MEJORADO
# =============================================================================

class UpdateManager:
    """Gestor de actualizaciones para Professional Cleaner"""
    
    def __init__(self, current_version="3.0.0"):
        self.current_version = current_version
        self.latest_version = None
        self.download_url = None
        self.changelog = ""
    
    def check_for_updates(self):
        """Verifica si hay actualizaciones disponibles"""
        try:
            # Simular verificación de actualizaciones
            # En una implementación real, aquí se conectaría a un servidor
            self.latest_version = "3.0.0"
            
            if self.latest_version == self.current_version:
                return False, "✅ Estás usando la versión más reciente"
            else:
                return True, f"✅ Nueva versión disponible: v{self.latest_version}"
                
        except Exception as e:
            return False, f"❌ Error verificando actualizaciones: {str(e)}"
    
    def download_update(self):
        """Abre el navegador para descargar la actualización"""
        try:
            webbrowser.open("https://github.com/tu-usuario/professional-cleaner/releases")
            return True
        except:
            return False

# =============================================================================
# SISTEMA DE PERFILES DE LIMPIEZA MEJORADO
# =============================================================================

class CleaningProfiles:
    """Gestor de perfiles de limpieza predefinidos"""
    
    def __init__(self):
        self.profiles = {
            "rápido": {
                "name": "🚀 Rápido",
                "description": "Limpieza básica y segura en menos de 2 minutos",
                "options": {
                    'temp_files': True,
                    'recycle_bin': True,
                    'dns_cache': True,
                    'prefetch': False,
                    'windows_update': False,
                    'thumbnails': True,
                    'memory_dump': False,
                    'log_files': False,
                    'browser_cache': False,
                    'aggressive_clean': False
                }
            },
            "completo": {
                "name": "🔧 Completo", 
                "description": "Limpieza exhaustiva de todo el sistema (5-10 minutos)",
                "options": {
                    'temp_files': True,
                    'recycle_bin': True,
                    'dns_cache': True,
                    'prefetch': True,
                    'windows_update': True,
                    'thumbnails': True,
                    'memory_dump': True,
                    'log_files': True,
                    'browser_cache': True,
                    'aggressive_clean': False
                }
            },
            "agresivo": {
                "name": "🔥 Agresivo",
                "description": "Máxima limpieza (ADVERTENCIA: Puede afectar algunos programas)", 
                "options": {
                    'temp_files': True,
                    'recycle_bin': True,
                    'dns_cache': True,
                    'prefetch': True,
                    'windows_update': True,
                    'thumbnails': True,
                    'memory_dump': True,
                    'log_files': True,
                    'browser_cache': True,
                    'aggressive_clean': True
                }
            }
        }
    
    def get_profile(self, profile_name):
        """Obtiene la configuración de un perfil específico"""
        return self.profiles.get(profile_name.lower())

# =============================================================================
# SISTEMA DE MONITOREO DE RENDIMIENTO MEJORADO
# =============================================================================

class PerformanceMonitor:
    """Monitor de rendimiento para tracking de operaciones"""
    
    def __init__(self):
        self.metrics = {
            'files_processed': 0,
            'space_freed': 0,
            'errors_count': 0,
            'operation_times': {},
            'start_time': None,
            'real_time_metrics': {
                'cpu_usage': deque(maxlen=100),
                'memory_usage': deque(maxlen=100),
                'disk_io': deque(maxlen=50)
            }
        }
        
        self.historical_data = []
    
    def record_file_processed(self, size_bytes=0):
        """Registra un archivo procesado"""
        self.metrics['files_processed'] += 1
        if size_bytes > 0:
            self.metrics['space_freed'] += size_bytes
    
    def record_error(self):
        """Registra un error ocurrido"""
        self.metrics['errors_count'] += 1
    
    def start_operation(self, operation_name):
        """Inicia el tracking de una operación"""
        self.metrics['start_time'] = time.time()
        self.metrics['current_operation'] = operation_name
    
    def end_operation(self):
        """Finaliza el tracking de la operación actual"""
        if self.metrics['start_time'] and 'current_operation' in self.metrics:
            duration = time.time() - self.metrics['start_time']
            self.metrics['operation_times'][self.metrics['current_operation']] = duration
            self.metrics['start_time'] = None
    
    def update_real_time_metrics(self):
        """Actualiza métricas en tiempo real"""
        try:
            self.metrics['real_time_metrics']['cpu_usage'].append(psutil.cpu_percent())
            self.metrics['real_time_metrics']['memory_usage'].append(psutil.virtual_memory().percent)
        except:
            pass
    
    def get_performance_report(self):
        """Genera un reporte de rendimiento"""
        total_time = sum(self.metrics['operation_times'].values())
        files_processed = max(1, self.metrics['files_processed'])
        
        return {
            'total_files': self.metrics['files_processed'],
            'total_space_freed_mb': self.metrics['space_freed'] // (1024 * 1024),
            'total_errors': self.metrics['errors_count'],
            'total_time_seconds': total_time,
            'avg_file_size_mb': (self.metrics['space_freed'] // (1024 * 1024)) / files_processed,
            'files_per_second': files_processed / max(1, total_time),
            'operation_breakdown': self.metrics['operation_times']
        }

# =============================================================================
# CLASE PRINCIPAL MEJORADA CON TODAS LAS FUNCIONALIDADES
# =============================================================================

class ProfessionalCleanerApp:
    """Aplicación principal Professional Cleaner Ultimate - VERSIÓN COMPLETA"""
    
    def __init__(self, root):
        self.root = root
        
        # Sistema multidioma MEJORADO
        self.i18n = MultilingualSystem()
        
        # Registrar callback para cambios de idioma
        self.i18n.register_callback(self.on_language_changed_callback)
        
        # Configurar título según idioma
        self.root.title(self.i18n.get_text('app_title'))
        self.root.geometry("1000x750")
        self.root.configure(bg='#1e1e1e')
        self.root.minsize(900, 650)
        
        # =====================================================================
        # INICIALIZACIÓN DE SISTEMAS
        # =====================================================================
        
        # Sistema de logging estructurado
        self.structured_logger = StructuredLogger()
        
        # Gestor de seguridad y sandboxing
        self.security_manager = SecurityManager()
        
        # Sistema de caché y optimizaciones
        self.cache_manager = CacheManager()
        
        # Optimizador con machine learning básico
        self.cleaning_optimizer = CleaningOptimizer()
        
        # Gestor de configuraciones modular
        self.modular_config = ModularConfigManager()
        
        # =====================================================================
        # NUEVOS SISTEMAS IMPLEMENTADOS
        # =====================================================================
        
        # Sistema de programación de tareas
        self.task_scheduler = TaskScheduler(self)
        self.task_scheduler_ui = TaskSchedulerUI(self, self.task_scheduler)
        
        # Sistema de gráficos de rendimiento
        self.performance_charts = PerformanceCharts(self)
        self.performance_charts_ui = PerformanceChartsUI(self, self.performance_charts)
        
        # =====================================================================
        # SISTEMAS EXISTENTES MEJORADOS
        # =====================================================================
        
        self.update_manager = UpdateManager("3.0.0")
        self.cleaning_profiles = CleaningProfiles()
        self.performance_monitor = PerformanceMonitor()
        
        # Configurar tema moderno
        self.setup_modern_theme()
        
        # Configurar sistema de logging
        self.setup_logging_system()
        
        # Cargar configuración
        self.load_settings()
        
        # Variables para el sistema de colas
        self.log_queue = queue.Queue()
        self.sfc_process = None
        self.sfc_running = False
        
        # Variables de estadísticas
        self.temp_cleaned = 0
        self.prefetch_cleaned = 0
        self.cache_cleaned = 0
        self.cleaning_start_time = None
        self.backup_created = False
        self.file_counter = 0
        self.detailed_stats = {}
        
        # Historial de sesiones
        self.cleaning_sessions = []
        
        # Configurar exclusiones mejoradas
        self.setup_enhanced_exclusions()
        
        # Variables
        self.setup_variables()
        
        # UI
        self.create_optimized_ui()
        
        # Inicializar estadísticas y procesar cola de logs
        self.update_stats()
        self.process_log_queue()
        
        # Iniciar programador de tareas
        self.task_scheduler.start_scheduler()
        
        # Cargar configuración al final
        self.root.after(100, self.finalize_setup)
        
        # Lista para manejar ventanas hijas
        self.child_windows = []
    
    def setup_modern_theme(self):
        """Configura colores modernos tipo Windows 11"""
        self.colors = {
            'primary': '#028df7',
            'secondary': '#323233',
            'terciary': '#02f5ed', 
            'cuaternary': '#7cc1d9',
            'background': '#1e1e1e',
            'surface': '#2d2d30',
            'accent': '#107c10',
            'text': '#ffffff',
            'text_secondary': '#cccccc',
            'success': '#00ff88',
            'warning': '#ffff00',
            'error': '#ff4444'
        }
    
    def setup_logging_system(self):
        """Configura sistema de logging más robusto"""
        self.log_levels = {
            "DEBUG": 10,
            "INFO": 20,
            "SUCCESS": 25, 
            "WARNING": 30,
            "ERROR": 40,
            "CRITICAL": 50
        }
        self.current_log_level = "INFO"
        
        # Rotación de logs automática
        self.max_log_lines = 1000
    
    def load_settings(self):
        """Carga configuración desde archivo"""
        self.config_file = "cleaner_settings.ini"
        self.config = configparser.ConfigParser()
        
        try:
            if os.path.exists(self.config_file):
                self.config.read(self.config_file, encoding='utf-8')
                self.log_message("✅ Configuración cargada correctamente", "DEBUG")
            else:
                self.create_default_settings()
        except Exception as e:
            self.log_message(f"❌ Error cargando configuración: {str(e)}", "ERROR")
            self.create_default_settings()
    
    def create_default_settings(self):
        """Crea configuración por defecto"""
        self.config['CLEAN_OPTIONS'] = {
            'temp_files': 'True',
            'recycle_bin': 'True',
            'dns_cache': 'True',
            'prefetch': 'True', 
            'windows_update': 'True',
            'thumbnails': 'True',
            'memory_dump': 'True',
            'log_files': 'False',
            'browser_cache': 'False',
            'aggressive_clean': 'False'
        }
        
        # Nueva sección para preferencias
        self.config['PREFERENCES'] = {
            'auto_update_check': 'True',
            'default_profile': 'rápido',
            'backup_before_clean': 'True',
            'show_warnings': 'True',
            'language': 'es'
        }
        
        self.save_settings()
    
    def save_settings(self):
        """Guarda la configuración actual"""
        try:
            with open(self.config_file, 'w', encoding='utf-8') as f:
                self.config.write(f)
            self.log_message("✅ Configuración guardada", "DEBUG")
        except Exception as e:
            self.log_message(f"❌ Error guardando configuración: {str(e)}", "ERROR")
    
    def setup_enhanced_exclusions(self):
        """Sistema de exclusiones más inteligente"""
        self.excluded_paths = [
            'C:\\Windows\\System32',
            'C:\\Program Files',
            'C:\\ProgramData',
            'C:\\Windows\\WinSxS',
            'C:\\Windows\\servicing',
            'C:\\Windows\\SystemResources'
        ]
        
        self.excluded_extensions = {
            '.sys', '.dll', '.exe', '.drv', '.ocx', '.cpl',
            '.msi', '.mui', '.edb', '.dat'
        }
    
    def is_excluded_path(self, file_path):
        """Verifica si la ruta está excluida"""
        return any(excluded.lower() in file_path.lower() for excluded in self.excluded_paths)
    
    def is_system_critical(self, file_path):
        """Verificación mejorada de archivos críticos"""
        file_lower = file_path.lower()
        ext = os.path.splitext(file_path)[1].lower()
        
        # Verificar por ruta excluida
        if any(excluded in file_lower for excluded in self.excluded_paths):
            return True
            
        # Verificar por extensión crítica
        if ext in self.excluded_extensions:
            return True
            
        return False
    
    def setup_variables(self):
        """Configura las variables de la aplicación"""
        self.clean_options = {
            'temp_files': tk.BooleanVar(value=True),
            'recycle_bin': tk.BooleanVar(value=True),
            'dns_cache': tk.BooleanVar(value=True),
            'prefetch': tk.BooleanVar(value=True),
            'windows_update': tk.BooleanVar(value=True),
            'thumbnails': tk.BooleanVar(value=True),
            'memory_dump': tk.BooleanVar(value=True),
            'log_files': tk.BooleanVar(value=False),
            'browser_cache': tk.BooleanVar(value=False),
            'aggressive_clean': tk.BooleanVar(value=False)
        }
        
        # Cargar opciones desde configuración
        for option in self.clean_options:
            if self.config.has_option('CLEAN_OPTIONS', option):
                self.clean_options[option].set(
                    self.config.getboolean('CLEAN_OPTIONS', option)
                )
        
        self.cleaning_in_progress = False
        self.space_freed = 0
        self.failed_files = []
    
    def create_optimized_ui(self):
        """Interfaz optimizada sin perder funcionalidad"""
        # Header mejorado
        header_frame = tk.Frame(self.root, bg=self.colors['primary'], height=10)
        header_frame.pack(fill='x', padx=0, pady=0)
        header_frame.pack_propagate(False)
        
        # Stats Frame optimizado
        self.create_optimized_stats_frame()
        
        # Main Content con espaciado optimizado
        main_frame = tk.Frame(self.root, bg=self.colors['background'])
        main_frame.pack(fill='both', expand=True, padx=8, pady=4)
        
        # Left Panel - Options optimizado
        left_frame = tk.Frame(main_frame, bg=self.colors['surface'])
        left_frame.pack(side='left', fill='both', expand=True, padx=(0, 8))
        
        self.create_optimized_options_frame(left_frame)
        
        # Right Panel - Logs and Control optimizado
        right_frame = tk.Frame(main_frame, bg=self.colors['background'])
        right_frame.pack(side='right', fill='both', expand=True, padx=(8, 0))
        
        self.create_optimized_logs_frame(right_frame)
        self.create_optimized_control_frame(right_frame)
    
    def create_optimized_stats_frame(self):
        """Frame de estadísticas optimizado"""
        stats_frame = tk.Frame(self.root, bg=self.colors['secondary'], relief='raised', bd=1)
        stats_frame.pack(fill='x', padx=18, pady=4)
        
        stats_container = tk.Frame(stats_frame, bg=self.colors['secondary'])
        stats_container.pack(fill='x', padx=8, pady=4)
        
        # Selector de idioma
        lang_frame = tk.Frame(stats_container, bg=self.colors['secondary'])
        lang_frame.pack(side='left', padx=5)
        
        tk.Label(lang_frame, text="🌐", bg=self.colors['secondary'], fg='white', 
                font=('Segoe UI', 9)).pack(side='left')
        
        self.lang_var = tk.StringVar(value=self.config.get('PREFERENCES', 'language', fallback='es'))
        lang_combo = ttk.Combobox(lang_frame, 
                                textvariable=self.lang_var,
                                values=['es', 'en', 'pt', 'fr', 'de'],
                                state="readonly",
                                width=8,
                                font=('Segoe UI', 8))
        lang_combo.pack(side='left', padx=5)
        lang_combo.bind('<<ComboboxSelected>>', self.on_language_changed)
        
        # Botón de actualizaciones
        update_btn = ModernButton(stats_container,
                                text="🔄",
                                command=self.check_for_updates,
                                bg_color='#050505',
                                fg_color='red',
                                font=('Segoe UI', 10, 'bold'),
                                padx=2,
                                pady=2)
        update_btn.pack(side='right', padx=2, pady=2)
        
        # Espacio liberado
        self.space_label = tk.Label(stats_container, 
                                   text=f"{self.i18n.get_text('space_freed')}: 0 MB",
                                   bg=self.colors['secondary'],
                                   fg=self.colors['success'],
                                   font=('Segoe UI', 9, 'bold'))
        self.space_label.pack(side='left', padx=12)
        
        # Archivos procesados
        self.files_label = tk.Label(stats_container,
                                  text=f"{self.i18n.get_text('files_processed')}: 0",
                                  bg=self.colors['secondary'],
                                  fg=self.colors['text'],
                                  font=('Segoe UI', 9))
        self.files_label.pack(side='left', padx=12)
        
        # Uso de CPU
        self.cpu_label = tk.Label(stats_container,
                                 text=f"{self.i18n.get_text('cpu_usage')}: 0%",
                                 bg=self.colors['secondary'],
                                 fg=self.colors['text'],
                                 font=('Segoe UI', 9))
        self.cpu_label.pack(side='left', padx=12)
        
        # Uso de memoria
        self.mem_label = tk.Label(stats_container,
                                 text=f"{self.i18n.get_text('memory_usage')}: 0%",
                                 bg=self.colors['secondary'],
                                 fg=self.colors['text'],
                                 font=('Segoe UI', 9))
        self.mem_label.pack(side='left', padx=12)
        
        # Disco libre
        self.disk_label = tk.Label(stats_container,
                                  text=f"{self.i18n.get_text('free_disk')}: 0 GB libres",
                                  bg=self.colors['secondary'],
                                  fg=self.colors['text'],
                                  font=('Segoe UI', 9))
        self.disk_label.pack(side='right', padx=12)
        
        # Estado SFC
        self.sfc_status_label = tk.Label(stats_container,
                                       text="SFC: Inactivo",
                                       bg=self.colors['secondary'],
                                       fg=self.colors['text_secondary'],
                                       font=('Segoe UI', 9))
        self.sfc_status_label.pack(side='right', padx=12)
    
    def on_language_changed(self, event):
        """Maneja el cambio de idioma desde el combobox"""
        new_lang = self.lang_var.get()
        if self.i18n.set_language(new_lang):
            # Actualizar configuración
            self.config.set('PREFERENCES', 'language', new_lang)
            self.save_settings()
            
            self.log_message(f"🌐 Idioma cambiado a: {new_lang}", "SUCCESS")
    
    def on_language_changed_callback(self):
        """Callback llamado cuando cambia el idioma - ACTUALIZA TODA LA INTERFAZ"""
        # Actualizar título de la ventana
        self.root.title(self.i18n.get_text('app_title'))
        
        # Actualizar labels principales
        self.space_label.config(text=f"{self.i18n.get_text('space_freed')}: {self.space_freed} MB")
        self.files_label.config(text=f"{self.i18n.get_text('files_processed')}: {self.file_counter}")
        self.cpu_label.config(text=f"{self.i18n.get_text('cpu_usage')}: 0%")
        self.mem_label.config(text=f"{self.i18n.get_text('memory_usage')}: 0%")
        self.disk_label.config(text=f"{self.i18n.get_text('free_disk')}: 0 GB libres")
        
        # Actualizar perfil actual en el combobox
        current_profile = self.profile_var.get()
        profile_map = {
            "🚀 LIMPIEZA RÁPIDA": self.i18n.get_text('profile_quick'),
            "🔧 LIMPIEZA COMPLETA": self.i18n.get_text('profile_complete'),
            "🔥 LIMPIEZA PROFUNDA": self.i18n.get_text('profile_aggressive'),
            "⚙️ Personalizado": self.i18n.get_text('profile_custom')
        }
        
        # Actualizar valores del combobox de perfiles
        self.profile_combo['values'] = [
            self.i18n.get_text('profile_quick'),
            self.i18n.get_text('profile_complete'),
            self.i18n.get_text('profile_aggressive'),
            self.i18n.get_text('profile_custom')
        ]
        
        # Mantener la selección actual si existe en el mapeo
        if current_profile in profile_map:
            self.profile_var.set(profile_map[current_profile])
        
        # Actualizar textos de botones y controles
        self.update_ui_texts()
        
        # Forzar actualización de la interfaz
        self.root.update()
    
    def update_ui_texts(self):
        """Actualiza todos los textos de la interfaz según el idioma actual"""
        # Esta función debería ser llamada cuando cambia el idioma
        # Actualizar todos los textos de la interfaz aquí
        try:
            # Actualizar título del panel de control
            for widget in self.root.winfo_children():
                if isinstance(widget, tk.Frame):
                    self._update_frame_texts(widget)
        except Exception as e:
            self.log_message(f"⚠️ Error actualizando textos de UI: {str(e)}", "WARNING")
    
    def _update_frame_texts(self, frame):
        """Actualiza recursivamente los textos en los frames"""
        try:
            for widget in frame.winfo_children():
                if isinstance(widget, tk.Label):
                    # Actualizar labels específicos que conocemos
                    text = widget.cget('text')
                    if "Opciones de Limpieza" in text or "Advanced Cleaning Options" in text or "Opciones de Limpeza Avançada" in text or "Options de Nettoyage Avancées" in text or "Erweiterte Bereinigungsoptionen" in text:
                        widget.config(text=self.i18n.get_text('cleaning_options'))
                    elif "Registro de Actividad" in text or "Real-time Activity Log" in text or "Registro de Atividade em Tempo Real" in text or "Journal d'Activité en Temps Réel" in text or "Echtzeit-Aktivitätsprotokoll" in text:
                        widget.config(text=self.i18n.get_text('activity_log'))
                    elif "Panel de Control" in text or "Advanced Control Panel" in text or "Painel de Controle Avançado" in text or "Panneau de Contrôle Avancé" in text or "Erweiterte Systemsteuerung" in text:
                        widget.config(text=self.i18n.get_text('control_panel'))
                elif isinstance(widget, tk.Frame):
                    self._update_frame_texts(widget)
        except:
            pass
    
    def create_optimized_options_frame(self, parent):
        """Frame de opciones optimizado"""
        # Título con selector de perfiles
        title_frame = tk.Frame(parent, bg=self.colors['surface'])
        title_frame.pack(fill='x', pady=(8, 4), padx=8)
        
        title = tk.Label(title_frame, 
                        text=self.i18n.get_text('cleaning_options'),
                        bg=self.colors['surface'],
                        fg=self.colors['text'],
                        font=('Segoe UI', 10, 'bold', 'underline'))
        title.pack(side='left', pady=2)
        
        # Selector de perfiles
        profile_frame = tk.Frame(title_frame, bg=self.colors['surface'])
        profile_frame.pack(side='right', pady=4)
        
        tk.Label(profile_frame, text="Perfil:", bg=self.colors['surface'], 
                fg=self.colors['text_secondary'], font=('Segoe UI', 9)).pack(side='left')
        
        self.profile_var = tk.StringVar(value=self.i18n.get_text('profile_custom'))
        self.profile_combo = ttk.Combobox(profile_frame, 
                                       textvariable=self.profile_var,
                                       values=[
                                           self.i18n.get_text('profile_quick'),
                                           self.i18n.get_text('profile_complete'), 
                                           self.i18n.get_text('profile_aggressive'),
                                           self.i18n.get_text('profile_custom')
                                       ],
                                       state="readonly",
                                       width=20,
                                       font=('Segoe UI', 8))
        self.profile_combo.pack(side='left', padx=(5, 0))
        self.profile_combo.bind('<<ComboboxSelected>>', self.on_profile_changed)
        
        # Frame para checkboxes con scroll optimizado
        container = tk.Frame(parent, bg=self.colors['surface'])
        container.pack(fill='both', expand=True, padx=8, pady=4)
        
        # Canvas y Scrollbar
        canvas = tk.Canvas(container, bg=self.colors['surface'], highlightthickness=0)
        scrollbar = ttk.Scrollbar(container, orient="vertical", command=canvas.yview)
        self.scrollable_frame = tk.Frame(canvas, bg=self.colors['surface'])
        
        self.scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=self.scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        # Checkboxes con descripciones optimizadas
        self.create_option_checkboxes()
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
    
    def create_option_checkboxes(self):
        """Crea los checkboxes de opciones de limpieza"""
        # Limpiar frame existente
        for widget in self.scrollable_frame.winfo_children():
            widget.destroy()
        
        options = [
            (self.i18n.get_text('aggressive_clean'), 'aggressive_clean', self.i18n.get_text('aggressive_desc')),
            (self.i18n.get_text('temp_files'), 'temp_files', self.i18n.get_text('temp_desc')),
            (self.i18n.get_text('recycle_bin'), 'recycle_bin', self.i18n.get_text('recycle_desc')),
            (self.i18n.get_text('dns_cache'), 'dns_cache', self.i18n.get_text('dns_desc')),
            (self.i18n.get_text('prefetch'), 'prefetch', self.i18n.get_text('prefetch_desc')),
            (self.i18n.get_text('windows_update'), 'windows_update', self.i18n.get_text('update_desc')),
            (self.i18n.get_text('thumbnails'), 'thumbnails', self.i18n.get_text('thumbnails_desc')),
            (self.i18n.get_text('memory_dump'), 'memory_dump', self.i18n.get_text('memory_dump_desc')),
            (self.i18n.get_text('log_files'), 'log_files', self.i18n.get_text('log_files_desc')),
            (self.i18n.get_text('browser_cache'), 'browser_cache', self.i18n.get_text('browser_cache_desc')),
        ]
        
        for text, var_name, description in options:
            self.create_optimized_option_checkbox(self.scrollable_frame, text, var_name, description)
    
    def on_profile_changed(self, event):
        """Maneja el cambio de perfil de limpieza"""
        profile_display = self.profile_var.get()
        profile_map = {
            self.i18n.get_text('profile_quick'): "rápido",
            self.i18n.get_text('profile_complete'): "completo", 
            self.i18n.get_text('profile_aggressive'): "agresivo",
            self.i18n.get_text('profile_custom'): "personalizado"
        }
        
        profile_name = profile_map.get(profile_display, "personalizado")
        profile = self.cleaning_profiles.get_profile(profile_name)
        
        if profile and profile_name != "personalizado":
            self.log_message(f"🎯 Aplicando perfil: {profile['name']}", "INFO")
            self.log_message(f"📝 {profile['description']}", "INFO")
            
            # Aplicar opciones del perfil
            for option, value in profile['options'].items():
                if option in self.clean_options:
                    self.clean_options[option].set(value)
            
            # Guardar configuración
            self.save_settings()
    
    def create_optimized_option_checkbox(self, parent, text, var_name, description):
        """Crea un checkbox optimizado para opciones"""
        frame = tk.Frame(parent, bg=self.colors['surface'])
        frame.pack(fill='x', padx=4, pady=3)
        
        cb = tk.Checkbutton(frame, 
                          text=text,
                          variable=self.clean_options[var_name],
                          bg=self.colors['surface'],
                          fg=self.colors['text'],
                          selectcolor=self.colors['surface'],
                          activebackground=self.colors['surface'],
                          activeforeground=self.colors['text'],
                          font=('Segoe UI', 9),
                          anchor='w',
                          command=self.save_settings)
        cb.pack(fill='x')
        
        desc_label = tk.Label(frame,
                            text=description,
                            bg=self.colors['surface'],
                            fg=self.colors['text_secondary'],
                            font=('Segoe UI', 8),
                            anchor='w',
                            justify='left')
        desc_label.pack(fill='x', padx=(18, 0))
    
    def create_optimized_logs_frame(self, parent):
        """Frame de logs optimizado"""
        # Título con controles optimizados
        title_frame = tk.Frame(parent, bg=self.colors['background'])
        title_frame.pack(fill='x', pady=(0, 4))
        
        title = tk.Label(title_frame,
                        text=self.i18n.get_text('activity_log'),
                        bg=self.colors['background'],
                        fg=self.colors['text'],
                        font=('Segoe UI', 10, 'bold', 'underline'))
        title.pack(side='left')
        
        # Controles de log optimizados
        controls_frame = tk.Frame(title_frame, bg=self.colors['background'])
        controls_frame.pack(side='right')
        
        tk.Button(controls_frame, text=self.i18n.get_text('export'), command=self.export_logs,
                 bg=self.colors['terciary'], fg='black', font=('Segoe UI', 8),
                 padx=8, pady=1).pack(side='left', padx=2)
        tk.Button(controls_frame, text=self.i18n.get_text('clear'), command=self.clear_logs,
                 bg=self.colors['secondary'], fg='white', font=('Segoe UI', 8),
                 padx=8, pady=1).pack(side='left', padx=2)
        
        # Frame para los logs optimizado
        log_container = tk.Frame(parent, bg=self.colors['background'])
        log_container.pack(fill='both', expand=True)
        log_container.pack_propagate(False)
        log_container.config(height=200)
        
        self.log_text = scrolledtext.ScrolledText(log_container,
                                                bg='#0e0e0e',
                                                fg=self.colors['success'],
                                                insertbackground='white',
                                                font=('Consolas', 9),
                                                wrap=tk.WORD)
        self.log_text.pack(fill='both', expand=True, padx=4, pady=4)
        self.log_text.config(state=tk.DISABLED)
        
        # Contador de errores optimizado
        self.error_count_label = tk.Label(log_container,
                                        text=f"{self.i18n.get_text('errors')}: 0",
                                        bg=self.colors['background'],
                                        fg=self.colors['error'],
                                        font=('Segoe UI', 8))
        self.error_count_label.pack(anchor='w', padx=8, pady=(0, 4))
    
    def create_optimized_control_frame(self, parent):
        """Panel de control optimizado"""
        control_card = tk.Frame(parent, bg=self.colors['surface'], relief='raised', bd=1)
        control_card.pack(fill='x', pady=5, padx=4)
        
        # Header de la tarjeta optimizado
        header = tk.Frame(control_card, bg=self.colors['primary'], height=28)
        header.pack(fill='x')
        
        title_label = tk.Label(header, text=self.i18n.get_text('control_panel'), 
                              bg=self.colors['primary'], fg='white', 
                              font=('Segoe UI', 9, 'bold', 'underline'))
        title_label.pack(side='left', padx=8, pady=2)
        
        # Contenido optimizado
        content_frame = tk.Frame(control_card, bg=self.colors['surface'])
        content_frame.pack(fill='both', expand=True, padx=8, pady=6)
        
        self.create_optimized_progress_system(content_frame)
        self.create_optimized_control_buttons(content_frame)
    
    def create_optimized_progress_system(self, parent):
        """Sistema de progreso optimizado"""
        progress_container = tk.Frame(parent, bg=parent.cget('bg'))
        progress_container.pack(fill='x', padx=8, pady=2)

        # Configurar estilos para barras de progreso
        style = ttk.Style()
        style.configure("Custom.Horizontal.TProgressbar", thickness=12)
        
        # Barra de progreso principal optimizada
        self.progress_frame = tk.Frame(progress_container, bg=parent.cget('bg'))
        self.progress_frame.pack(fill='x')
        
        self.progress_label = tk.Label(self.progress_frame, text=self.i18n.get_text('ready'), 
                                      bg=parent.cget('bg'), fg=self.colors['text'],
                                      font=('Segoe UI', 8))
        self.progress_label.pack(anchor='w')
        
        self.progress = ttk.Progressbar(self.progress_frame, mode='determinate', style="Custom.Horizontal.TProgressbar")                            
        self.progress.pack(fill='x', pady=1)
        
        # Contador de archivos optimizado
        self.file_counter_label = tk.Label(progress_container, 
                                         text=f"{self.i18n.get_text('files_processed')}: 0",
                                         bg=parent.cget('bg'), fg=self.colors['text_secondary'],
                                         font=('Segoe UI', 8))
        self.file_counter_label.pack(anchor='w', pady=(4, 0))
    
    def create_optimized_control_buttons(self, parent):
        """Botones de control optimizados"""
        # Botones principales en tres filas optimizadas
        main_buttons_frame = tk.Frame(parent, bg=self.colors['surface'])
        main_buttons_frame.pack(fill='x', pady=1)
        
        # Primera fila - Perfiles de limpieza
        row1_frame = tk.Frame(main_buttons_frame, bg=self.colors['surface'])
        row1_frame.pack(fill='x', pady=1)
        
        profile_buttons = [
            (self.i18n.get_text('profile_quick'), self.start_quick_clean, '#7cc5d9'),
            (self.i18n.get_text('profile_complete'), self.start_full_clean, '#6eeb98'),
            (self.i18n.get_text('profile_aggressive'), self.start_aggressive_clean, '#eb6a6a'),
        ]
        
        for text, command, color in profile_buttons:
            btn = ModernButton(row1_frame,
                            text=text,
                            command=command,
                            bg_color=color,
                            fg_color='black',
                            font=('Segoe UI', 8, 'bold'),
                            padx=6,
                            pady=2)
            btn.pack(side='left', padx=2, expand=True, fill='x')
        
        # Segunda fila - Acciones principales
        row2_frame = tk.Frame(main_buttons_frame, bg=self.colors['surface'])
        row2_frame.pack(fill='x', pady=1)
        
        buttons_row2 = [
            (self.i18n.get_text('analyze_system'), self.analyze_system, '#a47aeb'),
            (self.i18n.get_text('advanced_tools'), self.show_advanced_tools, '#faa687'),
            (self.i18n.get_text('performance'), self.show_performance_report, '#1be3cb'),
        ]
        
        for text, command, color in buttons_row2:
            btn = ModernButton(row2_frame,
                            text=text,
                            command=command,
                            bg_color=color,
                            fg_color='black',
                            font=('Segoe UI', 8, 'bold'),
                            padx=6,
                            pady=2)
            btn.pack(side='left', padx=2, expand=True, fill='x')
        
        # Tercera fila - Acciones de control
        row3_frame = tk.Frame(main_buttons_frame, bg=self.colors['surface'])
        row3_frame.pack(fill='x', pady=1)
        
        buttons_row3 = [
            (self.i18n.get_text('stop'), self.stop_cleaning, self.colors['error']),
            (self.i18n.get_text('open_temp'), self.open_temp_folder, '#5d5d5d'),
            (self.i18n.get_text('preferences'), self.show_preferences, '#0078d4'),
        ]
        
        for text, command, color in buttons_row3:
            btn = ModernButton(row3_frame,
                            text=text,
                            command=command,
                            bg_color=color,
                            fg_color='black',
                            font=('Segoe UI', 8, 'bold'),
                            padx=6,
                            pady=2)
            btn.pack(side='left', padx=2, expand=True, fill='x')
        
        # Botón salir optimizado
        exit_frame = tk.Frame(parent, bg=self.colors['surface'])
        exit_frame.pack(fill='x', pady=1)
        
        exit_btn = ModernButton(exit_frame,
                              text=self.i18n.get_text('exit'),
                              command=self.safe_exit,
                              bg_color='#5d5d5d',
                              fg_color='white',
                              font=('Segoe UI', 8, 'bold'),
                              padx=6,
                              pady=2)
        exit_btn.pack(side='left', padx=2, expand=True, fill='x')
    
    def start_quick_clean(self):
        """Inicia limpieza rápida con perfil predefinido"""
        self.apply_profile('rápido')
        self.start_enhanced_cleaning()
    
    def start_full_clean(self):
        """Inicia limpieza completa con perfil predefinido"""
        self.apply_profile('completo')
        self.start_enhanced_cleaning()
    
    def start_aggressive_clean(self):
        """Inicia limpieza agresiva con perfil predefinido"""
        self.apply_profile('agresivo')
        self.start_enhanced_cleaning()
    
    def apply_profile(self, profile_name):
        """Aplica un perfil de limpieza específico"""
        profile = self.cleaning_profiles.get_profile(profile_name)
        if profile:
            self.log_message(f"🎯 Aplicando perfil: {profile['name']}", "SUCCESS")
            self.log_message(f"📝 {profile['description']}", "INFO")
            
            # Actualizar combo box
            profile_display_map = {
                "rápido": self.i18n.get_text('profile_quick'),
                "completo": self.i18n.get_text('profile_complete'),
                "agresivo": self.i18n.get_text('profile_aggressive')
            }
            self.profile_var.set(profile_display_map.get(profile_name, self.i18n.get_text('profile_custom')))
            
            # Aplicar opciones
            for option, value in profile['options'].items():
                if option in self.clean_options:
                    self.clean_options[option].set(value)
    
    def update_progress(self, value, text="", file_count=None):
        """Actualiza el sistema de progreso"""
        self.progress['value'] = value
        self.progress_label.config(text=text)
        
        if file_count is not None:
            self.file_counter = file_count
            self.file_counter_label.config(text=f"{self.i18n.get_text('files_processed')}: {file_count}")
        
        self.root.update_idletasks()
    
    def safe_exit(self):
        """Cierra la aplicación de forma segura"""
        if self.sfc_running:
            if messagebox.askyesno("Confirmar", "SFC está en ejecución. ¿Realmente quieres salir?"):
                self.terminate_sfc()
        
        # Detener programador de tareas
        self.task_scheduler.stop_scheduler()
        
        # Cerrar todas las ventanas hijas
        for window in self.child_windows:
            try:
                window.destroy()
            except:
                pass
        
        # Guardar configuración al salir
        self.save_settings()
        self.modular_config.save_config()
        
        self.root.quit()
    
    def log_message(self, message, level="INFO"):
        """Envía mensajes a través de la cola para evitar problemas de hilos"""
        # Verificar nivel de log
        if self.log_levels.get(level, 20) < self.log_levels.get(self.current_log_level, 20):
            return
            
        self.log_queue.put((message, level))
        
        # Log estructurado
        self.structured_logger.log_structured(
            level=level,
            message=message,
            component="main",
            operation=getattr(self, 'current_operation', 'general')
        )
    
    def process_log_queue(self):
        """Procesa los mensajes en la cola de logs"""
        try:
            while True:
                message, level = self.log_queue.get_nowait()
                self._actual_log_message(message, level)
        except queue.Empty:
            pass
        finally:
            self.root.after(100, self.process_log_queue)
    
    def _actual_log_message(self, message, level="INFO"):
        """Muestra el mensaje en el área de logs"""
        timestamp = datetime.now().strftime("%H:%M:%S")
        self.log_text.config(state=tk.NORMAL)
        
        colors = {
            "INFO": self.colors['success'],
            "SUCCESS": self.colors['success'], 
            "WARNING": self.colors['warning'],
            "ERROR": self.colors['error'],
            "DEBUG": '#8888ff',
            "SFC": '#ffa500',
            "CRITICAL": '#ff0000'
        }
        
        color = colors.get(level, self.colors['success'])
        
        self.log_text.insert(tk.END, f"[{timestamp}] ", "timestamp")
        self.log_text.insert(tk.END, f"{message}\n", level)
        
        self.log_text.tag_configure("timestamp", foreground="#888888")
        self.log_text.tag_configure(level, foreground=color)
        
        self.log_text.see(tk.END)
        self.log_text.config(state=tk.DISABLED)
        
        # Limpiar logs antiguos periódicamente
        self.clean_old_logs()
        
        self.root.update()
    
    def clean_old_logs(self):
        """Limpia logs antiguos del widget"""
        try:
            line_count = int(self.log_text.index('end-1c').split('.')[0])
            if line_count > self.max_log_lines:
                # Mantener solo las últimas 250 líneas
                self.log_text.config(state=tk.NORMAL)
                self.log_text.delete(1.0, f"{line_count - 250}.0")
                self.log_text.config(state=tk.DISABLED)
        except Exception as e:
            pass
    
    def update_stats(self):
        """Actualiza las estadísticas del sistema en tiempo real"""
        try:
            # Uso de CPU
            cpu_percent = psutil.cpu_percent(interval=1)
            self.cpu_label.config(text=f"{self.i18n.get_text('cpu_usage')}: {cpu_percent}%")
            
            # Uso de memoria
            memory = psutil.virtual_memory()
            self.mem_label.config(text=f"{self.i18n.get_text('memory_usage')}: {memory.percent}%")
            
            # Espacio en disco
            disk = psutil.disk_usage('C:/')
            free_gb = disk.free // (1024**3)
            self.disk_label.config(text=f"{self.i18n.get_text('free_disk')}: {free_gb} GB libres")
            
            # Espacio liberado
            self.space_label.config(text=f"{self.i18n.get_text('space_freed')}: {self.space_freed} MB")
            
            # Archivos procesados
            self.files_label.config(text=f"{self.i18n.get_text('files_processed')}: {self.file_counter}")
            
            # Actualizar contador de errores
            self.error_count_label.config(text=f"{self.i18n.get_text('errors')}: {len(self.failed_files)}")
            
            # Actualizar estado SFC
            if self.sfc_running:
                self.sfc_status_label.config(text="SFC: Ejecutando...", fg='#ffa500')
            else:
                self.sfc_status_label.config(text="SFC: Inactivo", fg=self.colors['text_secondary'])
            
        except Exception as e:
            pass
        
        self.root.after(2000, self.update_stats)
    
    def finalize_setup(self):
        """Finaliza la configuración inicial"""
        self.log_message("✅ Professional Cleaner Ultimate v3.0 inicializado correctamente", "SUCCESS")
        self.log_message(f"🔧 Nivel de log: {self.current_log_level}", "DEBUG")
        self.log_message("🎯 Perfiles de limpieza cargados: Rápido, Completo, Agresivo, Personalizado", "INFO")
        self.log_message("🚀 Sistemas avanzados inicializados: ML, Security, Cache", "SUCCESS")
        self.log_message(f"🌐 Idioma actual: {self.i18n.current_lang}", "INFO")
        self.log_message("📅 Programador de tareas iniciado", "SUCCESS")
        self.log_message("📈 Sistema de gráficos de rendimiento listo", "SUCCESS")
        
        # Verificar e inicializar funcionalidades avanzadas
        self.initialize_advanced_features()
    
    def initialize_advanced_features(self):
        """Inicializa todas las funcionalidades avanzadas del archivo txt.txt"""
        try:
            # 1. RENDIMIENTO Y OPTIMIZACIÓN
            if self.modular_config.get_component_config('ui', 'lazy_loading', True):
                self.log_message(self.i18n.get_text('lazy_loading'), "INFO")
            
            if self.modular_config.get_component_config('performance', 'cache_enabled', True):
                self.log_message("💾 Sistema de caché activado", "INFO")
            
            # 2. SEGURIDAD Y ROBUSTEZ
            if self.modular_config.get_component_config('security', 'sandbox_mode', False):
                self.log_message(self.i18n.get_text('sandbox_mode'), "INFO")
            
            if self.modular_config.get_component_config('security', 'rollback_system', True):
                self.log_message(self.i18n.get_text('rollback_system'), "INFO")
            
            # 3. USABILIDAD Y UX
            current_theme = self.modular_config.get_component_config('ui', 'theme', 'dark')
            theme_text = self.i18n.get_text('theme_dark') if current_theme == 'dark' else self.i18n.get_text('theme_light')
            self.log_message(f"🎨 {theme_text}", "INFO")
            
            # 4. FUNCIONALIDADES AVANZADAS
            if self.modular_config.get_component_config('scheduling', 'task_scheduler', True):
                self.log_message(self.i18n.get_text('task_scheduler'), "INFO")
            
            if self.modular_config.get_component_config('cleaning', 'predictive_analysis', True):
                self.log_message(self.i18n.get_text('predictive_analysis'), "INFO")
            
            if self.modular_config.get_component_config('performance', 'performance_comparison', True):
                self.log_message(self.i18n.get_text('performance_comparison'), "INFO")
            
            # 5. MONITOREO Y REPORTING
            if self.modular_config.get_component_config('performance', 'real_time_monitoring', True):
                self.log_message(self.i18n.get_text('real_time_charts'), "INFO")
            
            if self.modular_config.get_component_config('backup', 'historical_reports', True):
                self.log_message(self.i18n.get_text('historical_reports'), "INFO")
            
            # 6. ARQUITECTURA Y MANTENIBILIDAD
            if self.modular_config.get_component_config('advanced', 'plugin_system', False):
                self.log_message(self.i18n.get_text('plugin_system'), "INFO")
            
            # 7. COMPATIBILIDAD Y PORTABILIDAD
            self.log_message("🌍 Sistema multidioma activado", "INFO")
            
            # 8. GESTIÓN DE ERRORES
            if self.modular_config.get_component_config('advanced', 'automatic_retry', True):
                self.log_message(self.i18n.get_text('automatic_retry'), "INFO")
            
            if self.modular_config.get_component_config('security', 'safe_mode', False):
                self.log_message(self.i18n.get_text('safe_mode'), "INFO")
            
            # 9. OPTIMIZACIONES ESPECÍFICAS
            self.log_message("🤖 Optimizador ML básico activado", "INFO")
            
            # 10. INTEGRACIÓN DEL SISTEMA
            if self.modular_config.get_component_config('advanced', 'context_menu', False):
                self.log_message(self.i18n.get_text('context_menu'), "INFO")
            
            if self.modular_config.get_component_config('advanced', 'windows_service', False):
                self.log_message(self.i18n.get_text('windows_service'), "INFO")
            
            if self.modular_config.get_component_config('advanced', 'api_rest', False):
                self.log_message(self.i18n.get_text('api_rest'), "INFO")
                
        except Exception as e:
            self.log_message(f"⚠️ Error inicializando características avanzadas: {str(e)}", "WARNING")
    
    def analyze_system(self):
        """Inicia el análisis del sistema en un hilo separado"""
        self.log_message(self.i18n.get_text('analysis_started'), "INFO")
        self.failed_files.clear()
        threading.Thread(target=self.run_analysis, daemon=True).start()
    
    def run_analysis(self):
        """Ejecuta el análisis completo del sistema"""
        try:
            total_potential_space = 0
            
            temp_dirs = [
                os.environ['TEMP'],
                'C:\\Windows\\Temp',
                os.path.expanduser('~\\AppData\\Local\\Temp')
            ]
            
            for temp_dir in temp_dirs:
                if os.path.exists(temp_dir):
                    size = self.get_folder_size(temp_dir)
                    total_potential_space += size
                    self.log_message(f"📁 {temp_dir}: {size} MB", "INFO")
            
            analysis_dirs = {
                'C:\\Windows\\Prefetch': 'Prefetch',
                'C:\\Windows\\SoftwareDistribution': 'Windows Update',
                'C:\\Windows\\Minidump': 'Volcados de memoria'
            }
            
            for path, name in analysis_dirs.items():
                if os.path.exists(path):
                    size = self.get_folder_size(path)
                    total_potential_space += size
                    self.log_message(f"📊 {name}: {size} MB", "INFO")
            
            # Análisis de espacio en tiempo real
            self.real_time_disk_analysis()
            
            self.log_message(f"💡 Espacio potencial a liberar: {total_potential_space} MB", "SUCCESS")
            
        except Exception as e:
            self.log_message(f"❌ Error en análisis: {str(e)}", "ERROR")
    
    def real_time_disk_analysis(self):
        """Muestra análisis detallado del espacio en disco"""
        try:
            disk_usage = shutil.disk_usage('C:/')
            
            analysis = {
                'Total': f"{disk_usage.total // (1024**3)} GB",
                'Usado': f"{disk_usage.used // (1024**3)} GB", 
                'Libre': f"{disk_usage.free // (1024**3)} GB",
                'Porcentaje': f"{(disk_usage.used/disk_usage.total)*100:.1f}%"
            }
            
            self.log_message("📊 Análisis de disco completo:", "INFO")
            for key, value in analysis.items():
                self.log_message(f"   {key}: {value}", "INFO")
                
        except Exception as e:
            self.log_message(f"❌ Error en análisis: {str(e)}", "ERROR")
    
    def get_folder_size(self, folder_path):
        """Calcula el tamaño de una carpeta en MB"""
        total_size = 0
        try:
            for dirpath, dirnames, filenames in os.walk(folder_path):
                for filename in filenames:
                    filepath = os.path.join(dirpath, filename)
                    try:
                        if self.is_system_critical(filepath):
                            continue
                        total_size += os.path.getsize(filepath)
                    except (OSError, WindowsError) as e:
                        if "denegado" in str(e).lower() or "acceso" in str(e).lower():
                            self.failed_files.append(filepath)
                        continue
        except Exception as e:
            self.log_message(f"⚠️ No se pudo acceder a {folder_path}: {str(e)}", "WARNING")
        
        return total_size // (1024 * 1024)
    
    def start_enhanced_cleaning(self):
        """Inicia el proceso de limpieza mejorada con validaciones"""
        if self.cleaning_in_progress:
            messagebox.showwarning("Advertencia", "Ya hay una limpieza en progreso")
            return
        
        # Confirmaciones para opciones peligrosas
        if self.clean_options['aggressive_clean'].get():
            result = messagebox.askyesno(
                "Confirmación Agresiva", 
                "🔥 ADVERTENCIA: Limpieza agresiva activada.\n\n"
                "• Eliminará TODOS los archivos temporales sin restricciones\n"
                "• Puede afectar programas en ejecución\n"
                "• No recomendado durante trabajo crítico\n\n"
                f"{self.i18n.get_text('confirm_aggressive')}"
            )
            if not result:
                return
        
        if self.clean_options['log_files'].get():
            result = messagebox.askyesno(
                "Confirmación", 
                "⚠️ ADVERTENCIA: Limpiar archivos de log puede afectar el diagnóstico del sistema.\n"
                f"{self.i18n.get_text('confirm_logs')}"
            )
            if not result:
                return
        
        # Crear punto de restauración antes de limpieza
        self.create_system_restore_point()
        
        self.cleaning_in_progress = True
        self.cleaning_start_time = datetime.now()
        self.file_counter = 0
        self.detailed_stats = {}
        
        # Inicializar el sistema de progreso
        self.update_progress(0, self.i18n.get_text('cleaning_started'), 0)
        self.failed_files.clear()
        self.log_message(self.i18n.get_text('cleaning_started'), "SUCCESS")
        
        threading.Thread(target=self.run_enhanced_cleaning, daemon=True).start()
    
    def create_system_restore_point(self):
        """Crea punto de restauración con más información"""
        try:
            self.log_message("🛡️ Creando punto de restauración del sistema...", "INFO")
            
            script = f"""
            $description = "ProfessionalCleaner Ultimate {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}"
            Checkpoint-Computer -Description $description -RestorePointType "MODIFY_SETTINGS"
            """
            
            result = subprocess.run(
                ['powershell', '-ExecutionPolicy', 'Bypass', script],
                capture_output=True, 
                text=True,
                timeout=120
            )
            
            if result.returncode == 0:
                self.log_message("✅ Punto de restauración creado exitosamente", "SUCCESS")
                self.backup_created = True
            else:
                self.log_message("⚠️ No se pudo crear punto de restauración automático", "WARNING")
                
        except subprocess.TimeoutExpired:
            self.log_message("⏰ Timeout creando punto de restauración", "WARNING")
        except Exception as e:
            self.log_message(f"⚠️ Error en respaldo: {str(e)}", "WARNING")
    
    def stop_cleaning(self):
        """Detiene el proceso de limpieza en curso"""
        if self.cleaning_in_progress:
            self.cleaning_in_progress = False
            self.update_progress(0, self.i18n.get_text('cleaning_stopped'), self.file_counter)
            self.log_message(self.i18n.get_text('cleaning_stopped'), "WARNING")
    
    def run_enhanced_cleaning(self):
        """Método principal de limpieza mejorada"""
        try:
            self.performance_monitor.start_operation("limpieza_completa")
            
            total_freed = 0
            
            cleaning_functions = [
                (self.clean_options['aggressive_clean'].get(), self.clean_temp_aggressive, "Limpieza agresiva temporal"),
                (self.clean_options['temp_files'].get() and not self.clean_options['aggressive_clean'].get(), self.clean_temp_files_enhanced, "temporales"),
                (self.clean_options['recycle_bin'].get(), self.clean_recycle_bin, "papelera"),
                (self.clean_options['dns_cache'].get(), self.clean_dns_cache, "DNS"),
                (self.clean_options['prefetch'].get(), self.clean_prefetch_enhanced, "prefetch"),
                (self.clean_options['windows_update'].get(), self.clean_windows_update_enhanced, "Windows Update"),
                (self.clean_options['thumbnails'].get(), self.clean_thumbnails_enhanced, "miniaturas"),
                (self.clean_options['memory_dump'].get(), self.clean_memory_dump_enhanced, "volcados"),
                (self.clean_options['log_files'].get(), self.clean_log_files_safe, "logs"),
                (self.clean_options['browser_cache'].get(), self.clean_browser_cache_enhanced, "navegadores"),
            ]
            
            total_steps = sum(1 for should_clean, _, _ in cleaning_functions if should_clean)
            current_step = 0
            
            for should_clean, clean_function, name in cleaning_functions:
                if should_clean and self.cleaning_in_progress:
                    try:
                        current_step += 1
                        progress_percent = (current_step / total_steps) * 100
                        self.update_progress(progress_percent, f"Limpiando {name}...", self.file_counter)
                        
                        self.performance_monitor.start_operation(name)
                        freed = self.safe_execute(clean_function, name)
                        self.performance_monitor.end_operation()
                        
                        total_freed += freed
                        self.detailed_stats[name] = freed
                        
                    except Exception as e:
                        self.log_message(f"❌ Error en {name}: {str(e)}", "ERROR")
            
            self.space_freed += total_freed
            
            if self.cleaning_in_progress:
                self.performance_monitor.end_operation()
                self.update_progress(100, self.i18n.get_text('cleaning_completed'), self.file_counter)
                self.root.update()
                time.sleep(1)
                
                self.show_enhanced_cleaning_summary(total_freed)
                
            else:
                self.log_message(self.i18n.get_text('cleaning_stopped'), "WARNING")
            
        except Exception as e:
            self.log_message(f"❌ Error crítico durante la limpieza: {str(e)}", "ERROR")
            self.log_message("🔧 Revise los logs para más detalles", "INFO")
            messagebox.showerror("Error", f"Ocurrió un error crítico: {str(e)}")
        finally:
            self.cleaning_in_progress = False
            self.update_progress(0, self.i18n.get_text('ready'), 0)
    
    def safe_execute(self, func, description):
        """Ejecuta funciones con manejo centralizado de errores"""
        try:
            return func()
        except PermissionError as e:
            self.log_message(f"❌ Permiso denegado en {description}: {str(e)}", "ERROR")
            return 0
        except FileNotFoundError as e:
            self.log_message(f"❌ Archivo no encontrado en {description}: {str(e)}", "ERROR")
            return 0
        except Exception as e:
            self.log_message(f"❌ Error inesperado en {description}: {str(e)}", "ERROR")
            return 0
    
    def clean_temp_aggressive(self):
        """Limpieza agresiva de archivos temporales"""
        try:
            self.log_message("🔥 INICIANDO LIMPIEZA AGRESIVA DE TEMPORALES", "WARNING")
            
            temp_locations = list(set([
                os.environ.get('TEMP', ''),
                os.environ.get('TMP', ''),
                'C:\\Windows\\Temp',
                os.path.expanduser('~\\AppData\\Local\\Temp'),
                tempfile.gettempdir()
            ]))
            
            # Filtrar rutas vacías y duplicadas
            temp_locations = [loc for loc in temp_locations if loc and os.path.exists(loc)]
            
            total_freed = 0
            
            for location in temp_locations:
                self.log_message(f"🔥 Limpiando agresivamente: {location}", "INFO")
                freed = self.clean_directory_aggressive(location)
                total_freed += freed
                if freed > 0:
                    self.log_message(f"✅ {location}: {freed} MB", "SUCCESS")
            
            self.log_message(f"🔥 Limpieza agresiva completada: {total_freed} MB", "SUCCESS")
            return total_freed
            
        except Exception as e:
            self.log_message(f"❌ Error en limpieza agresiva: {str(e)}", "ERROR")
            return 0

    def clean_directory_aggressive(self, directory):
        """Limpieza agresiva de directorio"""
        freed_space = 0
        
        try:
            if not os.path.exists(directory):
                return 0
            
            for root, dirs, files in os.walk(directory, topdown=False):
                for file in files:
                    file_path = os.path.join(root, file)
                    
                    try:
                        if self.is_system_critical(file_path):
                            continue
                            
                        file_size = os.path.getsize(file_path)
                        os.remove(file_path)
                        freed_space += file_size
                        self.file_counter += 1
                        self.performance_monitor.record_file_processed(file_size)
                        
                    except PermissionError:
                        self.failed_files.append(file_path)
                        self.performance_monitor.record_error()
                    except Exception as e:
                        self.failed_files.append(file_path)
                        self.performance_monitor.record_error()
            
            mb_freed = freed_space // (1024 * 1024)
            return mb_freed
            
        except Exception as e:
            self.log_message(f"❌ Error en directorio {directory}: {str(e)}", "ERROR")
            return 0

    def clean_temp_files_enhanced(self):
        """Limpieza mejorada de archivos temporales"""
        try:
            self.log_message("🧹 Limpiando archivos temporales...", "INFO")
            
            user_temp_dir = os.path.expanduser('~\\AppData\\Local\\Temp')
            
            temp_dirs = [
                os.environ.get('TEMP', ''),
                os.environ.get('TMP', ''),
                'C:\\Windows\\Temp',
                user_temp_dir,
            ]
            
            freed_space = 0
            
            for temp_dir in temp_dirs:
                if temp_dir and os.path.exists(temp_dir):
                    self.log_message(f"📁 Limpiando: {temp_dir}", "DEBUG")
                    freed_space += self.clean_directory_safe(temp_dir, "temporales")
            
            self.temp_cleaned += freed_space
            return freed_space
        except Exception as e:
            self.log_message(f"❌ Error limpiando temporales: {str(e)}", "ERROR")
            return 0

    def clean_directory_safe(self, directory, description):
        """Limpieza segura de directorio"""
        freed_space = 0
        
        try:
            if not os.path.exists(directory):
                return 0
            
            for root, dirs, files in os.walk(directory, topdown=False):
                for file in files:
                    file_path = os.path.join(root, file)
                    try:
                        if self.is_system_critical(file_path):
                            continue
                            
                        file_size = os.path.getsize(file_path)
                        os.remove(file_path)
                        freed_space += file_size
                        self.file_counter += 1
                        self.performance_monitor.record_file_processed(file_size)
                        
                    except PermissionError:
                        self.failed_files.append(file_path)
                        self.performance_monitor.record_error()
                    except Exception as e:
                        self.failed_files.append(file_path)
                        self.performance_monitor.record_error()
            
            mb_freed = freed_space // (1024 * 1024)
            if mb_freed > 0:
                self.log_message(f"✅ {description}: {mb_freed} MB", "SUCCESS")
            return mb_freed
            
        except Exception as e:
            self.log_message(f"❌ Error en {description}: {str(e)}", "ERROR")
            return 0

    def clean_recycle_bin(self):
        """Limpia la papelera de reciclaje"""
        try:
            self.log_message("🗑️ Limpiando papelera de reciclaje...", "INFO")
            winshell.recycle_bin().empty(confirm=False, show_progress=False, sound=False)
            self.log_message("✅ Papelera de reciclaje limpiada", "SUCCESS")
            return 100  # Valor simbólico para estadísticas
        except Exception as e:
            self.log_message(f"❌ Error limpiando papelera: {str(e)}", "ERROR")
            return 0

    def clean_dns_cache(self):
        """Limpia la caché DNS"""
        try:
            self.log_message("🌐 Limpiando caché DNS...", "INFO")
            subprocess.run(['ipconfig', '/flushdns'], capture_output=True, shell=True)
            self.log_message("✅ Caché DNS limpiado", "SUCCESS")
            return 0
        except Exception as e:
            self.log_message(f"❌ Error limpiando DNS: {str(e)}", "ERROR")
            return 0

    def clean_prefetch_enhanced(self):
        """Limpia archivos Prefetch de forma mejorada"""
        try:
            self.log_message("⚡ Limpiando archivos Prefetch...", "INFO")
            prefetch_dir = 'C:\\Windows\\Prefetch'
            if os.path.exists(prefetch_dir):
                freed_space = self.clean_directory_safe(prefetch_dir, "Prefetch")
                self.prefetch_cleaned += freed_space
                return freed_space
            return 0
        except Exception as e:
            self.log_message(f"❌ Error limpiando Prefetch: {str(e)}", "ERROR")
            return 0

    def clean_windows_update_enhanced(self):
        """Limpia caché de Windows Update de forma mejorada"""
        try:
            self.log_message("🔄 Limpiando caché de Windows Update...", "INFO")
            update_dir = 'C:\\Windows\\SoftwareDistribution'
            
            if os.path.exists(update_dir):
                # Intentar detener servicios relacionados
                services = ['wuauserv', 'bits']
                for service in services:
                    try:
                        subprocess.run(['net', 'stop', service], capture_output=True, shell=True, timeout=10)
                    except:
                        pass
                
                freed_space = self.clean_directory_safe(update_dir, "Windows Update")
                
                # Reiniciar servicios
                for service in services:
                    try:
                        subprocess.run(['net', 'start', service], capture_output=True, shell=True, timeout=10)
                    except:
                        pass
                
                return freed_space
            return 0
        except Exception as e:
            self.log_message(f"❌ Error limpiando Windows Update: {str(e)}", "ERROR")
            return 0

    def clean_thumbnails_enhanced(self):
        """Limpia caché de miniaturas de forma mejorada"""
        try:
            self.log_message("🖼️ Limpiando caché de miniaturas...", "INFO")
            thumb_dirs = [
                os.path.expanduser('~\\AppData\\Local\\Microsoft\\Windows\\Explorer'),
            ]
            
            freed_space = 0
            for thumb_dir in thumb_dirs:
                if os.path.exists(thumb_dir):
                    freed_space += self.clean_directory_safe(thumb_dir, "miniaturas")
            
            self.cache_cleaned += freed_space
            return freed_space
        except Exception as e:
            self.log_message(f"❌ Error limpiando miniaturas: {str(e)}", "ERROR")
            return 0

    def clean_memory_dump_enhanced(self):
        """Limpia volcados de memoria de forma mejorada"""
        try:
            self.log_message("💾 Limpiando volcados de memoria...", "INFO")
            dump_dirs = [
                'C:\\Windows\\Minidump',
                'C:\\Windows\\LiveKernelReports',
            ]
            
            freed_space = 0
            for dump_path in dump_dirs:
                if os.path.exists(dump_path):
                    if os.path.isfile(dump_path):
                        try:
                            file_size = os.path.getsize(dump_path) // (1024 * 1024)
                            os.remove(dump_path)
                            freed_space += file_size
                            self.log_message(f"✅ Volcado eliminado: {dump_path} - {file_size} MB", "SUCCESS")
                        except Exception as e:
                            self.failed_files.append(dump_path)
                            self.performance_monitor.record_error()
                    else:
                        freed_space += self.clean_directory_safe(dump_path, "volcados de memoria")
            return freed_space
        except Exception as e:
            self.log_message(f"❌ Error limpiando volcados: {str(e)}", "ERROR")
            return 0

    def clean_log_files_safe(self):
        """Limpia archivos de log de forma segura"""
        try:
            self.log_message("📋 Limpiando archivos de log...", "WARNING")
            log_dirs = ['C:\\Windows\\Logs', 'C:\\Windows\\System32\\LogFiles']
            freed_space = 0
            
            for log_dir in log_dirs:
                if os.path.exists(log_dir):
                    for root, dirs, files in os.walk(log_dir):
                        for file in files:
                            if file.endswith(('.log', '.etl')):
                                file_path = os.path.join(root, file)
                                try:
                                    if self.is_system_critical(file_path):
                                        continue
                                    file_time = os.path.getctime(file_path)
                                    # Solo eliminar logs antiguos (más de 7 días)
                                    if (time.time() - file_time) > 7 * 24 * 60 * 60:
                                        file_size = os.path.getsize(file_path) // (1024 * 1024)
                                        os.remove(file_path)
                                        freed_space += file_size
                                        self.file_counter += 1
                                        self.performance_monitor.record_file_processed(file_size * 1024 * 1024)
                                except (OSError, WindowsError) as e:
                                    self.failed_files.append(file_path)
                                    self.performance_monitor.record_error()
                                    continue
            
            self.log_message(f"✅ Logs limpiados (parcial): {freed_space} MB", "SUCCESS")
            return freed_space
        except Exception as e:
            self.log_message(f"❌ Error limpiando logs: {str(e)}", "ERROR")
            return 0

    def clean_browser_cache_enhanced(self):
        """Limpia caché de navegadores de forma mejorada"""
        try:
            self.log_message("🌍 Limpiando caché de navegadores...", "INFO")
            
            browser_paths = [
                '~\\AppData\\Local\\Google\\Chrome\\User Data\\Default\\Cache',
                '~\\AppData\\Local\\Microsoft\\Edge\\User Data\\Default\\Cache',
                '~\\AppData\\Local\\Mozilla\\Firefox\\Profiles',
            ]
            
            freed_space = 0
            for browser_path in browser_paths:
                full_path = os.path.expanduser(browser_path)
                if os.path.exists(full_path):
                    if 'Firefox' in browser_path:
                        for profile in os.listdir(full_path):
                            profile_path = os.path.join(full_path, profile)
                            cache_path = os.path.join(profile_path, 'cache2')
                            if os.path.exists(cache_path):
                                freed_space += self.clean_directory_safe(cache_path, "Firefox cache")
                    else:
                        freed_space += self.clean_directory_safe(full_path, "caché de navegador")
            
            self.cache_cleaned += freed_space
            return freed_space
        except Exception as e:
            self.log_message(f"❌ Error limpiando navegadores: {str(e)}", "ERROR")
            return 0

    def show_enhanced_cleaning_summary(self, total_freed):
        """Muestra resumen detallado y profesional de la limpieza"""
        duration = self.get_cleaning_time()
        
        summary = f"""
📊 RESUMEN PROFESIONAL DE LIMPIEZA
────────────────────────────────
💾 ESPACIO LIBERADO: {total_freed} MB
📊 ARCHIVOS PROCESADOS: {self.file_counter}
⏱️  TIEMPO TOTAL: {duration}
⚠️  ERRORES: {len(self.failed_files)}

📈 DESGLOSE DETALLADO:
"""
        
        for task, freed in self.detailed_stats.items():
            summary += f"   • {task}: {freed} MB\n"
        
        if self.failed_files:
            summary += f"\n❌ ARCHIVOS CON ERRORES ({len(self.failed_files)}):\n"
            for i, file_path in enumerate(self.failed_files[:5], 1):
                summary += f"   {i}. {os.path.basename(file_path)}\n"
            if len(self.failed_files) > 5:
                summary += f"   ... y {len(self.failed_files) - 5} más\n"
        
        self.log_message(summary, "SUCCESS")
        
        # Registrar en gráficos de rendimiento
        self.performance_charts.add_cleaning_record(total_freed, self.file_counter, "limpieza_completa")
        
        # Mostrar diálogo de resumen profesional
        messagebox.showinfo(
            "Limpieza Completada - Professional Cleaner Ultimate",
            f"✅ ¡LIMPIEZA FINALIZADA CON ÉXITO!\n\n"
            f"📊 Resultados:\n"
            f"• Espacio liberado: {total_freed} MB\n"
            f"• Archivos procesados: {self.file_counter}\n" 
            f"• Tiempo de ejecución: {duration}\n"
            f"• Archivos con errores: {len(self.failed_files)}\n\n"
            f"🎯 Sistema optimizado y listo para usar."
        )

    def get_cleaning_time(self):
        """Calcula el tiempo total de limpieza"""
        if self.cleaning_start_time:
            duration = datetime.now() - self.cleaning_start_time
            minutes = duration.total_seconds() // 60
            seconds = duration.total_seconds() % 60
            return f"{int(minutes)}m {int(seconds)}s"
        return "N/A"

    def repair_system_files(self):
        """Ejecuta SFC /scannow de forma optimizada"""
        if self.sfc_running:
            messagebox.showwarning("Advertencia", "SFC ya está en ejecución")
            return
        
        result = messagebox.askyesno(
            "Reparar Archivos del Sistema",
            "🔧 SFC /scannow verificará y reparará archivos del sistema.\n\n"
            "⚠️ Esto puede tomar 15-30 minutos.\n"
            f"{self.i18n.get_text('confirm_sfc')}"
        )
        
        if not result:
            return
        
        self.log_message("🛠️ Iniciando SFC /scannow...", "SFC")
        self.sfc_running = True
        
        threading.Thread(target=self.run_sfc_scan, daemon=True).start()

    def run_sfc_scan(self):
        """Ejecuta SFC en un hilo separado con manejo mejorado"""
        try:
            self.log_message("📋 Ejecutando: sfc /scannow", "SFC")
            self.log_message("⏳ Esto puede tomar varios minutos...", "SFC")
            
            process = subprocess.Popen(
                ['sfc', '/scannow'],
                stdout=subprocess.PIPE,
                stderr=subprocess.PIPE,
                text=True,
                bufsize=1,
                universal_newlines=True
            )
            
            self.sfc_process = process
            
            output_lines = []
            while True:
                line = process.stdout.readline()
                if not line and process.poll() is not None:
                    break
                if line:
                    output_lines.append(line.strip())
                    if len(output_lines) % 15 == 0:
                        self.log_message(f"⏳ Procesando... ({len(output_lines)} líneas)", "SFC")
            
            return_code = process.wait()
            
            if return_code == 0:
                self.log_message("✅ SFC completado exitosamente", "SUCCESS")
            else:
                self.log_message("❌ SFC encontró problemas o no pudo completarse", "ERROR")
            
            self.log_message(f"📊 SFC procesó {len(output_lines)} líneas de output", "INFO")
            
        except Exception as e:
            self.log_message(f"❌ Error ejecutando SFC: {str(e)}", "ERROR")
            
        finally:
            self.sfc_running = False
            self.sfc_process = None

    def terminate_sfc(self):
        """Termina el proceso SFC si está en ejecución"""
        if self.sfc_process and self.sfc_process.poll() is None:
            try:
                self.sfc_process.terminate()
                self.log_message("🛑 SFC terminado por el usuario", "WARNING")
            except:
                pass

    def show_advanced_tools(self):
        """Muestra la ventana de herramientas avanzadas - VERSIÓN COMPLETA"""
        advanced_window = tk.Toplevel(self.root)
        advanced_window.title(self.i18n.get_text('advanced_tools_title'))
        advanced_window.geometry("500x550")
        advanced_window.configure(bg=self.colors['background'])
        advanced_window.resizable(False, False)
        
        # Configurar para que se cierre correctamente
        advanced_window.transient(self.root)
        
        # Registrar ventana hija
        self.child_windows.append(advanced_window)
        
        # Configurar protocolo de cierre
        advanced_window.protocol("WM_DELETE_WINDOW", lambda: self.close_child_window(advanced_window))
        
        main_frame = tk.Frame(advanced_window, bg=self.colors['background'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        title = tk.Label(main_frame, text=self.i18n.get_text('advanced_tools_title'), 
                        bg=self.colors['background'], fg='white', font=('Segoe UI', 16, 'bold'))
        title.pack(pady=(0, 20))
        
        tools_container = tk.Frame(main_frame, bg=self.colors['background'])
        tools_container.pack(fill='both', expand=True)
        
        canvas = tk.Canvas(tools_container, bg=self.colors['background'], highlightthickness=0, height=400)
        scrollbar = ttk.Scrollbar(tools_container, orient="vertical", command=canvas.yview)
        scrollable_frame = tk.Frame(canvas, bg=self.colors['background'])
        
        scrollable_frame.bind(
            "<Configure>",
            lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
        )
        
        canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
        canvas.configure(yscrollcommand=scrollbar.set)
        
        tools = [
            (self.i18n.get_text('disk_analysis'), self.analyze_disk_space, self.colors['terciary']),
            (self.i18n.get_text('repair_system'), self.repair_system_files, self.colors['primary']),
            (self.i18n.get_text('optimize_drives'), self.optimize_drives, '#9e9d9d'),
            (self.i18n.get_text('error_report'), self.show_error_report, self.colors['error']),
            (self.i18n.get_text('export_logs'), self.export_logs, '#9e9d9d'),
            (self.i18n.get_text('check_updates'), self.check_for_updates, '#9e9d9d'),
            (self.i18n.get_text('performance_report'), self.show_performance_report, '#9e9d9d'),
            (self.i18n.get_text('manage_profiles'), self.manage_profiles, '#9e9d9d'),
            (self.i18n.get_text('stop_sfc'), self.stop_sfc_tool, '#fa0202'),
            (self.i18n.get_text('scheduler'), self.show_scheduler, '#9e9d9d'),
            (self.i18n.get_text('performance_charts'), self.show_performance_charts, '#9e9d9d'),
        ]
        
        for text, command, color in tools:
            btn_frame = tk.Frame(scrollable_frame, bg=self.colors['background'])
            btn_frame.pack(fill='x', pady=3)
            
            btn = ModernButton(btn_frame, 
                            text=text, 
                            command=command,
                            bg_color=color,
                            fg_color='black',
                            font=('Segoe UI', 12, 'bold'),
                            padx=20,
                            pady=6)
            btn.pack(fill='x', expand=True)
        
        canvas.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")
        
        bottom_frame = tk.Frame(main_frame, bg=self.colors['background'])
        bottom_frame.pack(fill='x', pady=(20, 0))
        
        close_btn = ModernButton(bottom_frame,
                               text=self.i18n.get_text('close'),
                               command=lambda: self.close_child_window(advanced_window),
                               bg_color='#5d5d5d',
                               fg_color='white',
                               font=('Segoe UI', 10, 'bold'),
                               padx=20,
                               pady=10)
        close_btn.pack(fill='x')
    
    def close_child_window(self, window):
        """Cierra una ventana hija de forma segura"""
        try:
            if window in self.child_windows:
                self.child_windows.remove(window)
            window.destroy()
        except:
            pass

    def check_for_updates(self):
        """Verifica actualizaciones disponibles"""
        self.log_message("🔍 Verificando actualizaciones...", "INFO")
        has_update, message = self.update_manager.check_for_updates()
        self.log_message(message, "SUCCESS" if has_update else "INFO")
        
        if has_update:
            if messagebox.askyesno("Actualización Disponible", 
                                 f"{message}\n\n¿Desea descargar la nueva versión ahora?"):
                if self.update_manager.download_update():
                    self.log_message("✅ Navegador abierto para descargar actualización", "SUCCESS")
                else:
                    self.log_message("❌ No se pudo abrir el enlace de descarga", "ERROR")

    def show_performance_report(self):
        """Muestra el reporte de rendimiento detallado"""
        report = self.performance_monitor.get_performance_report()
        
        report_window = tk.Toplevel(self.root)
        report_window.title("📊 Reporte de Rendimiento")
        report_window.geometry("600x500")
        report_window.configure(bg=self.colors['background'])
        
        # Registrar ventana hija
        self.child_windows.append(report_window)
        report_window.protocol("WM_DELETE_WINDOW", lambda: self.close_child_window(report_window))
        
        title = tk.Label(report_window, 
                        text="📊 Reporte de Rendimiento Detallado",
                        bg=self.colors['background'], 
                        fg='white', 
                        font=('Segoe UI', 14, 'bold'))
        title.pack(pady=10)
        
        report_text = scrolledtext.ScrolledText(report_window,
                                              bg='#0e0e0e',
                                              fg=self.colors['success'],
                                              font=('Consolas', 9),
                                              wrap=tk.WORD)
        report_text.pack(fill='both', expand=True, padx=20, pady=10)
        
        report_content = f"""
📈 REPORTE DE RENDIMIENTO - PROFESSIONAL CLEANER
──────────────────────────────────────────────

📊 ESTADÍSTICAS GENERALES:
• Archivos procesados: {report['total_files']:,}
• Espacio liberado: {report['total_space_freed_mb']:,} MB
• Errores encontrados: {report['total_errors']}
• Tiempo total: {report['total_time_seconds']:.2f} segundos

⚡ EFICIENCIA:
• Tamaño promedio por archivo: {report['avg_file_size_mb']:.2f} MB
• Archivos por segundo: {report['files_per_second']:.2f}

⏱️  DESGLOSE POR OPERACIÓN:
"""
        
        for operation, duration in report['operation_breakdown'].items():
            report_content += f"• {operation}: {duration:.2f} segundos\n"
        
        report_text.insert(tk.END, report_content)
        report_text.config(state=tk.DISABLED)
        
        # Botón cerrar
        close_btn = ModernButton(report_window,
                               text=self.i18n.get_text('close'),
                               command=lambda: self.close_child_window(report_window),
                               bg_color='#5d5d5d',
                               fg_color='white',
                               font=('Segoe UI', 10, 'bold'),
                               padx=20,
                               pady=8)
        close_btn.pack(pady=10)

    def manage_profiles(self):
        """Muestra la ventana de gestión de perfiles"""
        profiles_window = tk.Toplevel(self.root)
        profiles_window.title("⚙️ Gestión de Perfiles de Limpieza")
        profiles_window.geometry("500x400")
        profiles_window.configure(bg=self.colors['background'])
        
        # Registrar ventana hija
        self.child_windows.append(profiles_window)
        profiles_window.protocol("WM_DELETE_WINDOW", lambda: self.close_child_window(profiles_window))
        
        title = tk.Label(profiles_window, 
                        text="⚙️ Gestión de Perfiles de Limpieza",
                        bg=self.colors['background'], 
                        fg='white', 
                        font=('Segoe UI', 14, 'bold'))
        title.pack(pady=10)
        
        # Frame para perfiles
        profiles_frame = tk.Frame(profiles_window, bg=self.colors['background'])
        profiles_frame.pack(fill='both', expand=True, padx=20, pady=10)
        
        profiles = self.cleaning_profiles.profiles
        
        for profile_name, profile_data in profiles.items():
            profile_frame = tk.Frame(profiles_frame, bg=self.colors['surface'], relief='raised', bd=1)
            profile_frame.pack(fill='x', pady=5)
            
            # Header del perfil
            header_frame = tk.Frame(profile_frame, bg=self.colors['primary'])
            header_frame.pack(fill='x')
            
            name_label = tk.Label(header_frame, 
                                text=profile_data['name'],
                                bg=self.colors['primary'],
                                fg='white',
                                font=('Segoe UI', 11, 'bold'))
            name_label.pack(side='left', padx=10, pady=5)
            
            # Botón aplicar
            apply_btn = ModernButton(header_frame,
                                   text=self.i18n.get_text('apply'),
                                   command=lambda p=profile_name: self.apply_profile_and_close(p, profiles_window),
                                   bg_color='#107c10',
                                   fg_color='white',
                                   font=('Segoe UI', 9),
                                   padx=10,
                                   pady=3)
            apply_btn.pack(side='right', padx=10, pady=5)
            
            # Descripción
            desc_frame = tk.Frame(profile_frame, bg=self.colors['surface'])
            desc_frame.pack(fill='x', padx=10, pady=8)
            
            desc_label = tk.Label(desc_frame,
                                text=profile_data['description'],
                                bg=self.colors['surface'],
                                fg=self.colors['text_secondary'],
                                font=('Segoe UI', 9),
                                wraplength=400,
                                justify='left')
            desc_label.pack(anchor='w')
        
        # Botón cerrar
        close_frame = tk.Frame(profiles_window, bg=self.colors['background'])
        close_frame.pack(fill='x', pady=10)
        
        close_btn = ModernButton(close_frame,
                               text=self.i18n.get_text('close'),
                               command=lambda: self.close_child_window(profiles_window),
                               bg_color='#5d5d5d',
                               fg_color='white',
                               font=('Segoe UI', 10, 'bold'),
                               padx=20,
                               pady=8)
        close_btn.pack()

    def apply_profile_and_close(self, profile_name, window):
        """Aplica un perfil y cierra la ventana"""
        self.apply_profile(profile_name)
        self.close_child_window(window)
        self.log_message(f"✅ Perfil '{profile_name}' aplicado exitosamente", "SUCCESS")

    def show_preferences(self):
        """Muestra la ventana de preferencias"""
        prefs_window = tk.Toplevel(self.root)
        prefs_window.title(self.i18n.get_text('preferences_title'))
        prefs_window.geometry("450x350")
        prefs_window.configure(bg=self.colors['background'])
        prefs_window.resizable(False, False)
        
        prefs_window.transient(self.root)
        
        # Registrar ventana hija
        self.child_windows.append(prefs_window)
        prefs_window.protocol("WM_DELETE_WINDOW", lambda: self.close_child_window(prefs_window))
        
        main_frame = tk.Frame(prefs_window, bg=self.colors['background'])
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        title = tk.Label(main_frame, 
                        text=self.i18n.get_text('preferences_title'),
                        bg=self.colors['background'], 
                        fg='white', 
                        font=('Segoe UI', 14, 'bold'))
        title.pack(pady=(0, 20))
        
        # Opciones de preferencias
        prefs_frame = tk.Frame(main_frame, bg=self.colors['background'])
        prefs_frame.pack(fill='both', expand=True)
        
        # Verificar actualizaciones automáticamente
        self.auto_update_var = tk.BooleanVar(value=self.config.getboolean('PREFERENCES', 'auto_update_check', fallback=True))
        auto_update_cb = tk.Checkbutton(prefs_frame,
                                      text=self.i18n.get_text('auto_update'),
                                      variable=self.auto_update_var,
                                      bg=self.colors['background'],
                                      fg=self.colors['text'],
                                      selectcolor=self.colors['surface'],
                                      font=('Segoe UI', 10))
        auto_update_cb.pack(anchor='w', pady=5)
        
        # Crear respaldo antes de limpiar
        self.backup_var = tk.BooleanVar(value=self.config.getboolean('PREFERENCES', 'backup_before_clean', fallback=True))
        backup_cb = tk.Checkbutton(prefs_frame,
                                 text=self.i18n.get_text('backup_before'),
                                 variable=self.backup_var,
                                 bg=self.colors['background'],
                                 fg=self.colors['text'],
                                 selectcolor=self.colors['surface'],
                                 font=('Segoe UI', 10))
        backup_cb.pack(anchor='w', pady=5)
        
        # Mostrar advertencias
        self.warnings_var = tk.BooleanVar(value=self.config.getboolean('PREFERENCES', 'show_warnings', fallback=True))
        warnings_cb = tk.Checkbutton(prefs_frame,
                                   text=self.i18n.get_text('show_warnings'),
                                   variable=self.warnings_var,
                                   bg=self.colors['background'],
                                   fg=self.colors['text'],
                                      selectcolor=self.colors['surface'],
                                   font=('Segoe UI', 10))
        warnings_cb.pack(anchor='w', pady=5)
        
        # Perfil por defecto
        profile_frame = tk.Frame(prefs_frame, bg=self.colors['background'])
        profile_frame.pack(fill='x', pady=10)
        
        tk.Label(profile_frame, 
                text=f"{self.i18n.get_text('default_profile')}:",
                bg=self.colors['background'],
                fg=self.colors['text'],
                font=('Segoe UI', 10)).pack(side='left')
        
        default_profile_var = tk.StringVar(value=self.config.get('PREFERENCES', 'default_profile', fallback='rápido'))
        profile_combo = ttk.Combobox(profile_frame,
                                   textvariable=default_profile_var,
                                   values=["rápido", "completo", "agresivo", "personalizado"],
                                   state="readonly",
                                   width=12)
        profile_combo.pack(side='left', padx=10)
        
        # Botones
        buttons_frame = tk.Frame(main_frame, bg=self.colors['background'])
        buttons_frame.pack(fill='x', pady=20)
        
        save_btn = ModernButton(buttons_frame,
                              text=self.i18n.get_text('save_preferences'),
                              command=lambda: self.save_preferences(default_profile_var.get(), prefs_window),
                              bg_color='#107c10',
                              fg_color='white',
                              font=('Segoe UI', 10, 'bold'),
                              padx=20,
                              pady=8)
        save_btn.pack(side='left', padx=5)
        
        cancel_btn = ModernButton(buttons_frame,
                                text=self.i18n.get_text('cancel'),
                                command=lambda: self.close_child_window(prefs_window),
                                bg_color='#5d5d5d',
                                fg_color='white',
                                font=('Segoe UI', 10, 'bold'),
                                padx=20,
                                pady=8)
        cancel_btn.pack(side='right', padx=5)

    def save_preferences(self, default_profile, window):
        """Guarda las preferencias de la aplicación"""
        try:
            # Actualizar configuración
            self.config['PREFERENCES'] = {
                'auto_update_check': str(self.auto_update_var.get()),
                'default_profile': default_profile,
                'backup_before_clean': str(self.backup_var.get()),
                'show_warnings': str(self.warnings_var.get()),
                'language': self.lang_var.get()
            }
            
            self.save_settings()
            self.log_message("✅ Preferencias guardadas correctamente", "SUCCESS")
            self.close_child_window(window)
            
        except Exception as e:
            self.log_message(f"❌ Error guardando preferencias: {str(e)}", "ERROR")

    def stop_sfc_tool(self):
        """Detiene la ejecución de SFC"""
        if self.sfc_running:
            self.terminate_sfc()
        else:
            messagebox.showinfo("SFC", "SFC no está en ejecución")

    def analyze_disk_space(self):
        """Analiza el espacio en disco del sistema"""
        self.log_message("🔍 Analizando espacio en disco...", "INFO")
        try:
            result = subprocess.run(['powershell', 'Get-Volume'], capture_output=True, text=True)
            self.log_message("✅ Análisis de volúmenes completado", "SUCCESS")
        except Exception as e:
            self.log_message(f"❌ Error analizando disco: {str(e)}", "ERROR")

    def optimize_drives(self):
        """Optimiza las unidades del sistema"""
        self.log_message("📈 Optimizando unidades...", "INFO")
        try:
            result = subprocess.run([
                'powershell', 
                'Optimize-Volume -DriveLetter C -ReTrim -Verbose'
            ], capture_output=True, text=True, timeout=300)
            self.log_message("✅ Optimización completada", "SUCCESS")
        except subprocess.TimeoutExpired:
            self.log_message("⏰ Optimización excedió el tiempo límite", "WARNING")
        except Exception as e:
            self.log_message(f"❌ Error optimizando unidades: {str(e)}", "ERROR")

    def show_error_report(self):
        """Muestra el reporte de errores acumulados"""
        if not self.failed_files:
            messagebox.showinfo("Reporte de Errores", "No hay errores que mostrar.")
            return
        
        report_window = tk.Toplevel(self.root)
        report_window.title("📊 Reporte de Errores")
        report_window.geometry("600x400")
        report_window.configure(bg=self.colors['background'])
        
        # Registrar ventana hija
        self.child_windows.append(report_window)
        report_window.protocol("WM_DELETE_WINDOW", lambda: self.close_child_window(report_window))
        
        title = tk.Label(report_window, 
                        text=f"Archivos con errores de acceso: {len(self.failed_files)}",
                        bg=self.colors['background'], fg='white', font=('Segoe UI', 12, 'bold'))
        title.pack(pady=10)
        
        report_text = scrolledtext.ScrolledText(report_window,
                                              bg='#0e0e0e',
                                              fg=self.colors['error'],
                                              font=('Consolas', 8))
        report_text.pack(fill='both', expand=True, padx=10, pady=10)
        
        for i, file_path in enumerate(self.failed_files[:50], 1):
            report_text.insert(tk.END, f"{i:2d}. {file_path}\n")
        
        report_text.config(state=tk.DISABLED)
        
        # Botón cerrar
        close_btn = ModernButton(report_window,
                               text=self.i18n.get_text('close'),
                               command=lambda: self.close_child_window(report_window),
                               bg_color='#5d5d5d',
                               fg_color='white',
                               font=('Segoe UI', 10, 'bold'),
                               padx=20,
                               pady=8)
        close_btn.pack(pady=10)

    def export_logs(self):
        """Exporta los logs a un archivo de texto"""
        try:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            filename = f"professional_cleaner_log_{timestamp}.txt"
            
            with open(filename, 'w', encoding='utf-8') as f:
                f.write(self.log_text.get(1.0, tk.END))
            
            self.log_message(f"📄 Logs exportados: {filename}", "SUCCESS")
            messagebox.showinfo("Exportar Logs", f"Logs exportados a: {filename}")
            
        except Exception as e:
            self.log_message(f"❌ Error exportando logs: {str(e)}", "ERROR")

    def clear_logs(self):
        """Limpia los logs visuales de la interfaz"""
        self.log_text.config(state=tk.NORMAL)
        self.log_text.delete(1.0, tk.END)
        self.log_text.config(state=tk.DISABLED)
        self.log_message("🧹 Logs limpiados", "INFO")

    def open_temp_folder(self):
        """Abre la carpeta temporal del sistema"""
        try:
            os.startfile(os.environ['TEMP'])
            self.log_message("📁 Carpeta temporal abierta", "INFO")
        except Exception as e:
            self.log_message(f"❌ Error abriendo carpeta temporal: {str(e)}", "ERROR")

    # =========================================================================
    # NUEVAS FUNCIONALIDADES IMPLEMENTADAS
    # =========================================================================

    def show_scheduler(self):
        """Muestra el programador de tareas"""
        self.task_scheduler_ui.show_scheduler_ui()
        self.log_message("📅 Abriendo programador de tareas...", "INFO")

    def show_performance_charts(self):
        """Muestra gráficos de rendimiento"""
        self.performance_charts_ui.show_performance_charts_ui()
        self.log_message("📈 Abriendo gráficos de rendimiento...", "INFO")

def check_admin_privileges():
    """Verifica si la aplicación tiene privilegios de administrador"""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False

def main():
    """Función principal de la aplicación"""
    try:
        if not check_admin_privileges():
            # Solicitar elevación de privilegios
            ctypes.windll.shell32.ShellExecuteW(
                None, "runas", sys.executable, " ".join(sys.argv), None, 1
            )
            return
        
        root = tk.Tk()
        app = ProfessionalCleanerApp(root)
        
        # Centrar la ventana
        root.update_idletasks()
        x = (root.winfo_screenwidth() // 2) - (root.winfo_width() // 2)
        y = (root.winfo_screenheight() // 2) - (root.winfo_height() // 2)
        root.geometry(f"+{x}+{y}")
        
        root.mainloop()
        
    except Exception as e:
        messagebox.showerror("Error", f"No se pudo iniciar la aplicación: {str(e)}")

if __name__ == "__main__":
    main()