package special;

import nta72.ParSets;
import nta72.Var;
import det.*;
import fehlerhandler.FehlerHandler;
import special.Node.SpecialProgram;
import vt.*;

public class SpecialInOuts
{
    public static final boolean active = true;
    public static final boolean inactive = false;
    
    //for Check Application Pulse (preemption applications)
    public static Ausgang checkPuls; //one second pulse in the cycle beginning for checking the application
    public static boolean usecheckPuls;
    private static int pulseSec;
    private static int pulseLen;
    private static boolean flag_setPuls = false;
    private static int counter_setPuls, tmp;

    //for UPS Power Input (Maatz)
	public static Detektor ups_power_off;
	public static Detektor ups_failure;
	public static Detektor ups_door_open;
	public static boolean useUpsInput;
    private static boolean gesendet, gesendet1;
    private static boolean gesendet2, gesendet3;
    private static boolean gesendet4, gesendet5;
    
    //********** for Check Application Pulse (preemption applications) **********
    public static void initCheckPuls(TeilKnoten node, boolean flag, int sec, int len) {
        if  (flag == active)
        {
        	usecheckPuls = true;
        	checkPuls = new Ausgang(node,   "checkPuls"     ,   252 );
            pulseSec = sec;
            pulseLen = len;
        }
        else
        {
        	usecheckPuls = false;
        }
    }

    public static void setCheckPulse()
    {
    	if (usecheckPuls == true)
    	{
    		if (Var.controller.isAppHaifa() && Var.tk1.isRegularProgram()) {
    			if (Var.tk1.getProgSek() == ParSets.checkPulse.get(Var.tk1.getAktProg().getNummer()-1)) {
    	        	checkPuls.setAusgang();
    				flag_setPuls = true;
    				counter_setPuls = 0;
    			}
    		} else if (Var.tk1.getAktProg().getNummer() == SpecialProgram.Dark.getProgramNumber()) {
    			if (Var.tk1.getProgZeit() == 10500) {
    				checkPuls.setAusgang();
    				flag_setPuls = true;
    				counter_setPuls = 0;
    			}
    		} else if (Var.tk1.getProgSek() == pulseSec) {
	        	checkPuls.setAusgang();
				flag_setPuls = true;
				counter_setPuls = 0;
	        }
	        
	    	if (flag_setPuls == true)
	    	{
	    		counter_setPuls++;
	        	if (Var.tk1.getZyklDauer() == 500)
	        		tmp = pulseLen * 2;
	        	else
	        		tmp = pulseLen;

	    		if (counter_setPuls > tmp)
	    		{
	    			flag_setPuls = false;
	    			checkPuls.resetAusgang();
	    		}
	    	}
	    	else
	    		checkPuls.resetAusgang();
    	}
    }
}