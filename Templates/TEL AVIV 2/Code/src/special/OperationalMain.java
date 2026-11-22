package special;
/************************************************************************************************
 *                                                                                              *
 *  Contractor     : M E N O R A                                                                *
 *  City/Authority : Haifa																		*
 *  Junction No.   : 201                                                                     	*
 *  Junction Name  : HaHistadrut / Ramp-Off North Bridge										*
 *  Equipmentno.   : h201                                                                    	*
 *                                                                                              *
 ************************************************************************************************/
import nta72.GreenWave;
import nta72.Var;
import special.Node.SpecialProgram;
import uhr.Uhr;
import vt.*;

public class OperationalMain extends MainFkt{
	private Node node;
	
	public OperationalMain(Node node) {
		super(node);
		this.node = node;
	}
    
	public void inJedemZyklus() {
		if ((!node.isRegularProgram() && !node.isInMaintenance() && !node.isInPoliceProgram()) || node.isOffline())
		{
			Node.Sync(node.getNummer());
			node.MainPhase.ResetCounters();
			node.timeToStartMapOnly = -1;
		}
		
	    node.getCurrCycleSec = node.getProgZeit();
	    if (Phase.getAktivePhase(this.node) != null) {
	    	node.getCurrStage = Phase.getAktivePhase(this.node).getNummer(); 
	    } else {
	    	node.getCurrStage = 0;
	    }
	    
        node.scheduler.executeScheduler();
	    
		vt.Programm actProg;
		actProg = node.getAktProg();
		if  (actProg == node.getDunkelProgramm()) {return;}
		
		++node.countVtVarUpdate;
		if (node.countVtVarUpdate >= node.checkVtVarUpdate)
		{
			vtvar.VtVar.update(node);
			node.countVtVarUpdate = 0;
		}

		Func.GlobalUpdateHaifa(node, actProg);

	    if (node.getNummer() == 1 && (Var.controller.isAppHaifa() || Var.controller.isAppJerusalem() || Var.controller.isAppTelAviv() || Var.controller.isAppNTA())) {
	    	Var.controller.dvi35.getId1();
	    }
	    
		Func.GlobalParam_update(node);
		
		if ((node.isInMaintenance() || node.isMaintenanceProgramRequest()) &&
			node.getProgWunsch(node, StgEbene.STG_ZENTRALE) == Vt.KEIN_PROGRAMMWUNSCH) {
			if (node.getProgWunsch(node, StgEbene.STG_MANUELL) != Vt.KEIN_PROGRAMMWUNSCH &&
				node.getProgWunsch(node, StgEbene.STG_MANUELL).getNummer() != (node.getProgWunsch(node, StgEbene.STG_UHR).getNummer() + SpecialProgram.MaintenanceFirst.getProgramNumber() - 1)) {
				
				node.setProgWunsch(Vt.findProgByNum(node.getProgWunsch(node, StgEbene.STG_UHR).getNummer() + SpecialProgram.MaintenanceFirst.getProgramNumber() - 1, node.getNummer()), StgEbene.STG_MANUELL);
			}
		}

	    if (node.getNummer() == 1) {
	    	GreenWave.operateGW();
	    	Tableau.checkEvent();
	    	Var.controller.dvi35.setStatus();
	    	GreenWave.SetGWactiveLed();
	    	SpecialInOuts.setCheckPulse();
	    }
	    
	    node.checkMap();
	    node.checkDetectors();
	    node.operationMainFunction();
	    
	    if (Var.controller.autoReset != null) {
	    	Var.controller.autoReset.run();
	    }
        
        if (node.clockProgram >= 0) {
            if (node.getProgWunsch(node, StgEbene.STG_UHR) == Vt.KEIN_PROGRAMMWUNSCH ||
                node.getProgWunsch(node, StgEbene.STG_UHR).getNummer() != node.clockProgram) {
                node.setProgWunsch(Vt.findProgByNum(node.clockProgram, node.getNummer()), StgEbene.STG_UHR);
            }
        } else {
            if (node.isClockReset) {
                Uhr.update();
                node.isClockReset = false;
            }
        }
	}
}