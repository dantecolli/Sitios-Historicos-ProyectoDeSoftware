from flask import Blueprint, request, render_template, redirect, url_for, flash, abort, jsonify
from src.core.models.FeatureFlags import FeatureFlag
from src.core.db import db
from src.web.controllers.auth import login_required

bp = Blueprint("flags", __name__, url_prefix="/flags")

# ---------- Rutas ----------
@bp.route("/", methods=["GET"])
@login_required
def index():
    """Lista todas las feature flags con sus estados"""
    try:
        flags = FeatureFlag.listar_todos()
        return render_template("flags/index.html", flags=flags)
    except Exception as e:
        flash(f"Error al cargar las flags: {str(e)}", "error")
        return render_template("flags/index.html", flags=[])

@bp.route("/<int:flag_id>/toggle", methods=["POST"])
def toggle(flag_id):
    """Activa o desactiva una feature flag"""
    try:
        # Buscar la flag
        flag_list = FeatureFlag.buscar_por(id=flag_id)
        if not flag_list:
            if request.is_json:
                return jsonify({"success": False, "error": "Flag no encontrada"}), 404
            flash("Flag no encontrada", "error")
            return redirect(url_for("flags.index"))
        
        flag = flag_list[0]
        
        # Cambiar el estado
        new_state = not flag.esta_activa
        flag.update(esta_activa=new_state)

        message = f"Flag '{flag.nombre}' {'activada' if new_state else 'desactivada'}"
        
        # Responder según el tipo de request
        if request.is_json:
            return jsonify({
                "success": True, 
                "message": message,
                "flag_id": flag_id,
                "new_state": new_state
            })
        else:
            flash(message, "success")
            return redirect(url_for("flags.index"))
            
    except Exception as e:
        error_msg = f"Error al cambiar estado de la flag: {str(e)}"
        if request.is_json:
            return jsonify({"success": False, "error": error_msg}), 500
        flash(error_msg, "error")
        return redirect(url_for("flags.index"))