package j0000;

import special.Dvi35ParametersBase;
import special.Node;
import vtvar.VarInt;
import vtvar.VtVarStrukt;

/**
 * @author Ilia Butvinnik
 * @version 0.0.1
 * @since 01/06/2019
 */
public class ParametersJerusalem extends Dvi35ParametersBase {
	public ParametersJerusalem() {
		super(200);
	}

    /* Config Tool Generator - Start */
    // write jerusalem parameters here
    /* Config Tool Generator - End */

    /*
	static final int[] parameters_indexes = {   1,   2,   3,   4,   5,   6,  7,  8,  9,  10, 11, 12, 13, 14, 15};
	//									    Dver  ver  cyc   gw  str    A   B  B1   C    A   B  B1   C  e5  q1
	static int[]       DVI35_P01          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};// 1 - ACTIVE
	static int[]       DVI35_P02          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  19,  7,  8, 53,  2,  2};// 2 - ACTIVE 
	static int[]       DVI35_P03          = {  1,   1, 100, 255,   1,   3,  1,  1,  1,  15,  5,  6, 39,  2,  2};// 3 - ACTIVE
	static int[]       DVI35_P04          = {  1,   1,  80, 255,   1,   3,  1,  1,  1,   9,  5,  6, 25,  2,  2};// 4 - ACTIVE  
	static int[]       DVI35_P05          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  40,  7,  8, 32,  2,  2};// 5 - ACTIVE	
	static int[]       DVI35_P06          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  23, 15, 16, 41,  2,  2};// 6 - ACTIVE
	static int[]       DVI35_P07          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  17,  7,  8, 55,  2,  2};// 7 - ACTIVE
	static int[]       DVI35_P08          = {  1,   1, 140, 255,   1,   3,  1,  1,  1,  31, 12, 13, 56,  2,  2};// 8 - ACTIVE
	static int[]       DVI35_P09          = {  1,   1, 140, 255,   1,   3,  1,  1,  1,  22, 12, 13, 65,  2,  2};// 9 - ACTIVE
	static int[]       DVI35_P10          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//10 - P01   
	static int[]       DVI35_P11          = {  1,   1, 120,   6,   2,   3,  1,  1,  1, 255,  7,  8, 45,  2,  2};//11 - ACTIVE 
	static int[]       DVI35_P12          = {  1,   1, 120,   6,   2,   3,  1,  1,  1, 255,  7,  8, 53,  2,  2};//12 - ACTIVE
	static int[]       DVI35_P13          = {  1,   1, 100,  67,   2,   3,  1,  1,  1, 255,  5,  6, 39,  2,  2};//13 - ACTIVE
	static int[]       DVI35_P14          = {  1,   1,  80,   6,   2,   3,  1,  1,  1, 255,  5,  6, 25,  2,  2};//14 - ACTIVE
	static int[]       DVI35_P15          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//15 - P01                                                                                                                                                                                                                                           	                                                                                                                                                                                                                                                                                                                                          
	static int[]       DVI35_P16          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//16 - P01   
	static int[]       DVI35_P17          = {  1,   1, 120,   6,   2,   3,  1,  1,  1, 255,  7,  8, 32,  2,  2};//17 - ACTIVE                                                                                                                                                                                                                                                        	                                                                                                                                                                                                                                                                                                                                          
	static int[]       DVI35_P18          = {  1,   1, 120,   6,   2,   3,  1,  1,  1, 255, 15, 16, 41,  2,  2};//18 - ACTIVE                                                                                                                                                                                                                                                       	                                                                                                                                                                                                                                                                                                                                          
	static int[]       DVI35_P19          = {  1,   1, 120,   6,   2,   3,  1,  1,  1, 255,  7,  8, 55,  2,  2};//19 - ACTIVE
	static int[]       DVI35_P20          = {  1,   1, 140,  83,   2,   3,  1,  1,  1, 255, 12, 13, 56,  2,  2};//20 - ACTIVE
	static int[]       DVI35_P21          = {  1,   1, 140,  50,   2,   3,  1,  1,  1, 255, 12, 13, 65,  2,  2};//21 - ACTIVE
	static int[]       DVI35_P22          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//22 - P01   
	static int[]       DVI35_P23          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//23 - P01   
	static int[]       DVI35_P24          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//24 - P01   
	static int[]       DVI35_P25          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//25 - P01   
	static int[]       DVI35_P26          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//26 - P01   
	static int[]       DVI35_P27          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//27 - P01   
	static int[]       DVI35_P28          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//28 - P01   
	static int[]       DVI35_P29          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//29 - P01   
	static int[]       DVI35_P30          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//30 - P01   
	static int[]       DVI35_P31          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//31 - P01   
	static int[]       DVI35_P32          = {  1,   1, 120, 255,   1,   3,  1,  1,  1,  27,  7,  8, 45,  2,  2};//32 - P01   
    */

	static int[]       DVI35_PLAN01                  = new int[257];

	// Indexes of constant parameters
	// TODO: update according to application
	public static final int DesignVer             = 0;
	public static final int VersionIndex          = 1;
	public static final int CycleTimeIndex        = 2;
	public static final int GreenWaveOffsetIndex  = 3;
	public static final int StructIndex           = 4;
	public static final int StartOfDetectorsIndex = 13; 
	
	// Parameters for stages extensions
	// write parameters stage here




// 	public static int GTmin_A_Duration;
// 	public static int GTmin_B_Duration;
// 	public static int GTmin_B1_Duration;
// 	public static int GTmin_C_Duration;
//
// 	public static int GTmax_A_Duration;
// 	public static int GTmax_B_Duration;
// 	public static int GTmax_B1_Duration;
// 	public static int GTmax_C_Duration;
	
	public static void SetParametersValues() {
	    // write stage indexes here


//		GTmin_A_Duration   = Var.controller.dvi35Parameters.parameters [ 5] * Var.ONE_SEC;
//		GTmin_B_Duration   = Var.controller.dvi35Parameters.parameters [ 6] * Var.ONE_SEC;
//		GTmin_B1_Duration   = Var.controller.dvi35Parameters.parameters[ 7] * Var.ONE_SEC;
//		GTmin_C_Duration   = Var.controller.dvi35Parameters.parameters [ 8] * Var.ONE_SEC;
		
//		GTmax_A_Duration   = Var.controller.dvi35Parameters.parameters [ 9] * Var.ONE_SEC;
//		GTmax_B_Duration   = Var.controller.dvi35Parameters.parameters [10] * Var.ONE_SEC;
//		GTmax_B1_Duration  = Var.controller.dvi35Parameters.parameters [11] * Var.ONE_SEC;
//		GTmax_C_Duration   = Var.controller.dvi35Parameters.parameters [12] * Var.ONE_SEC;
	}
	
	
	public void setGaps() {
        // write gap here

// 		Var.tk1.e5.gapUnit  	= VarInt.init(Var.tk1, "GAP E-5" 	, 1000, true, true, true);
// 		Var.tk1.q1_w_2.jamUnit 	= VarInt.init(Var.tk1, "JAM Q-1_W_2", 4000, true, true, true);
	}

	static int[] ulfail = new int[] { 20 };

	public void SetParameters() {
		setGaps();
		
		ParSets.pars_P01 = VtVarStrukt.init(Var.tk1, "DVI35_P01", initializeParameters(DVI35_P01, parameters_indexes, new int[] {  1, 51 }), true, true, true);
		ParSets.pars_P02 = VtVarStrukt.init(Var.tk1, "DVI35_P02", initializeParameters(DVI35_P02, parameters_indexes, new int[] {  2, 52 }), true, true, true);
		ParSets.pars_P03 = VtVarStrukt.init(Var.tk1, "DVI35_P03", initializeParameters(DVI35_P03, parameters_indexes, new int[] {  3, 53 }), true, true, true);
		ParSets.pars_P04 = VtVarStrukt.init(Var.tk1, "DVI35_P04", initializeParameters(DVI35_P04, parameters_indexes, new int[] {  4, 54 }), true, true, true);
		ParSets.pars_P05 = VtVarStrukt.init(Var.tk1, "DVI35_P05", initializeParameters(DVI35_P05, parameters_indexes, new int[] {  5, 55 }), true, true, true);
		ParSets.pars_P06 = VtVarStrukt.init(Var.tk1, "DVI35_P06", initializeParameters(DVI35_P06, parameters_indexes, new int[] {  6, 56 }), true, true, true);	    
		ParSets.pars_P07 = VtVarStrukt.init(Var.tk1, "DVI35_P07", initializeParameters(DVI35_P07, parameters_indexes, new int[] {  7, 57 }), true, true, true);
		ParSets.pars_P08 = VtVarStrukt.init(Var.tk1, "DVI35_P08", initializeParameters(DVI35_P08, parameters_indexes, new int[] {  8, 58 }), true, true, true);       	    	    
		ParSets.pars_P09 = VtVarStrukt.init(Var.tk1, "DVI35_P09", initializeParameters(DVI35_P09, parameters_indexes, new int[] {  9, 59 }), true, true, true);
		ParSets.pars_P10 = VtVarStrukt.init(Var.tk1, "DVI35_P10", initializeParameters(DVI35_P10, parameters_indexes, new int[] { 10, 60 }), true, true, true);	    
		ParSets.pars_P11 = VtVarStrukt.init(Var.tk1, "DVI35_P11", initializeParameters(DVI35_P11, parameters_indexes, new int[] { 11, 61 }), true, true, true);
		ParSets.pars_P12 = VtVarStrukt.init(Var.tk1, "DVI35_P12", initializeParameters(DVI35_P12, parameters_indexes, new int[] { 12, 62 }), true, true, true);
		ParSets.pars_P13 = VtVarStrukt.init(Var.tk1, "DVI35_P13", initializeParameters(DVI35_P13, parameters_indexes, new int[] { 13, 63 }), true, true, true);
		ParSets.pars_P14 = VtVarStrukt.init(Var.tk1, "DVI35_P14", initializeParameters(DVI35_P14, parameters_indexes, new int[] { 14, 64 }), true, true, true);
		ParSets.pars_P15 = VtVarStrukt.init(Var.tk1, "DVI35_P15", initializeParameters(DVI35_P15, parameters_indexes, new int[] { 15, 65 }), true, true, true);	    
		ParSets.pars_P16 = VtVarStrukt.init(Var.tk1, "DVI35_P16", initializeParameters(DVI35_P16, parameters_indexes, new int[] { 16, 66 }), true, true, true);	    
		ParSets.pars_P17 = VtVarStrukt.init(Var.tk1, "DVI35_P17", initializeParameters(DVI35_P17, parameters_indexes, new int[] { 17, 67 }), true, true, true);	    
		ParSets.pars_P18 = VtVarStrukt.init(Var.tk1, "DVI35_P18", initializeParameters(DVI35_P18, parameters_indexes, new int[] { 18, 68 }), true, true, true);	    
		ParSets.pars_P19 = VtVarStrukt.init(Var.tk1, "DVI35_P19", initializeParameters(DVI35_P19, parameters_indexes, new int[] { 19, 69 }), true, true, true);
		ParSets.pars_P20 = VtVarStrukt.init(Var.tk1, "DVI35_P20", initializeParameters(DVI35_P20, parameters_indexes, new int[] { 20, 70 }), true, true, true);	    
		ParSets.pars_P21 = VtVarStrukt.init(Var.tk1, "DVI35_P21", initializeParameters(DVI35_P21, parameters_indexes, new int[] { 21, 71 }), true, true, true);	    
		ParSets.pars_P22 = VtVarStrukt.init(Var.tk1, "DVI35_P22", initializeParameters(DVI35_P22, parameters_indexes, new int[] { 22, 72 }), true, true, true);	    
		ParSets.pars_P23 = VtVarStrukt.init(Var.tk1, "DVI35_P23", initializeParameters(DVI35_P23, parameters_indexes, new int[] { 23, 73 }), true, true, true);	    
		ParSets.pars_P24 = VtVarStrukt.init(Var.tk1, "DVI35_P24", initializeParameters(DVI35_P24, parameters_indexes, new int[] { 24, 74 }), true, true, true);	    
		ParSets.pars_P25 = VtVarStrukt.init(Var.tk1, "DVI35_P25", initializeParameters(DVI35_P25, parameters_indexes, new int[] { 25, 75 }), true, true, true);	    
		ParSets.pars_P26 = VtVarStrukt.init(Var.tk1, "DVI35_P26", initializeParameters(DVI35_P26, parameters_indexes, new int[] { 26, 76 }), true, true, true);	    
		ParSets.pars_P27 = VtVarStrukt.init(Var.tk1, "DVI35_P27", initializeParameters(DVI35_P27, parameters_indexes, new int[] { 27, 77 }), true, true, true);	    
		ParSets.pars_P28 = VtVarStrukt.init(Var.tk1, "DVI35_P28", initializeParameters(DVI35_P28, parameters_indexes, new int[] { 28, 78 }), true, true, true);	    
		ParSets.pars_P29 = VtVarStrukt.init(Var.tk1, "DVI35_P29", initializeParameters(DVI35_P29, parameters_indexes, new int[] { 29, 79 }), true, true, true);	    
		ParSets.pars_P30 = VtVarStrukt.init(Var.tk1, "DVI35_P30", initializeParameters(DVI35_P30, parameters_indexes, new int[] { 30, 80 }), true, true, true);	    
		ParSets.pars_P31 = VtVarStrukt.init(Var.tk1, "DVI35_P31", initializeParameters(DVI35_P31, parameters_indexes, new int[] { 31, 81 }), true, true, true);	    
		ParSets.pars_P32 = VtVarStrukt.init(Var.tk1, "DVI35_P32", initializeParameters(DVI35_P32, parameters_indexes, new int[] { 32, 82 }), true, true, true);
		
		ParSets.scheduler = VtVarStrukt.init(Var.tk1, "DVI35_PLAN01", DVI35_PLAN01, true, true, true);

		ParSets.ULFailParam = VtVarStrukt.init(Var.tk1, "ULFail", ulfail, true, true, true);
	}
	
	public int getVersion() {
		return Var.controller.dvi35Parameters.parameters[VersionIndex];
	}
	
	public int getStructure() {
		return Var.controller.dvi35Parameters.parameters[StructIndex];
	}
	
	public int getCycle() {
		return Var.controller.dvi35Parameters.parameters[CycleTimeIndex];
	}
	
	public int getOffset() {
		return Var.controller.dvi35Parameters.parameters[GreenWaveOffsetIndex];
	}
	
	public int getDetectors(Node node, int detectorIndex) {
		if (node.isOffline() || !node.isRegularProgram())
			return 0;
		return getDetectors(detectorIndex);
	}
	
	private int getDetectors(int detectorIndex) {
		return Var.controller.dvi35Parameters.parameters[StartOfDetectorsIndex + detectorIndex];
	}
}
