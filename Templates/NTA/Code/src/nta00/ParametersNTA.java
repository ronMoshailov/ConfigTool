package nta00;
/************************************************************************************************
 *                                                                                              *
 *  Contractor     : M E N O R A                                                                *
 *  City/Authority : Haifa																		*
 *  Junction No.   : 239                                                                     	*
 *  Junction Name  : Varburg / Rains / HaTkuma Yahiam - Maavar Hazaya							*
 *  Equipmentno.   : h239                                                                    	*
 *                                                                                              *
 ************************************************************************************************/

import special.Dvi35ParametersBase;
import special.Node;
import vtvar.VtVarStrukt;

/**
 * @author Ilia Butvinnik
 * @version 0.0.1
 * @since 01/06/2019
 */
public class ParametersNTA extends Dvi35ParametersBase {
	
//	private static int SP_MIN_NUMBER	=  0;
//	private static int SP_MAX_NUMBER	= 20;
	
	public ParametersNTA() {
		super(200);
	}

	static final int[] parameters_indexes_stucture_1 = {  1,   2,   3,   4,   5,   6,   7,   8,   9,  10,  11,  12,  13,  14,  15,  16,  17,  18,  19,  20,  21,  22};
	//													ver  str  cyc   sy   sy   sy  off  sp1  sp1  sp1  sp2  sp2  sp2  sp3  sp3  sp3  sp4  sp4  sp4  sp5  sp5  sp5
	//                                                                 min  max type  set  min type  max  min type  max  min type  max  min type  max  min type  max
	static int[]       DVI35_P01                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//ACTIVE
	static int[]       DVI35_P02                     = {  1,   0, 100,   0,  90,  21,  12,   0,  11,   0,   0,  11,   4,   0,  11,   6,   0,  11,   7,   0,  11,   2};//ACTIVE
	static int[]       DVI35_P03                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,  16,   0,  11,   7,   0,  11,  18,   0,  11,   2};//ACTIVE
	static int[]       DVI35_P04                     = {  1,   0,  90,   0,  80,  21,  54,   0,  11,   0,   0,  11,   5,   0,  11,   4,   0,  11,   5,   0,  11,   2};//ACTIVE
	static int[]       DVI35_P05                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   9,   0,  11,  17,   0,  11,   3};//ACTIVE
	static int[]       DVI35_P06                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   8,   0,  11,   8,   0,  11,  21,   0,  11,   2};//ACTIVE
	static int[]       DVI35_P07                     = {  1,   0, 100,   0,  90,  21,  12,   0,  11,   0,   0,  11,   3,   0,  11,   4,   0,  11,  10,   0,  11,   2};//ACTIVE
	static int[]       DVI35_P08                     = {  1,   0, 100,   0,  90,  21,  12,   0,  11,   0,   0,  11,   3,   0,  11,   8,   0,  11,   9,   0,  11,   3};//ACTIVE
	static int[]       DVI35_P09                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,  16,   0,  11,  10,   0,  11,  19,   0,  11,   3};//ACTIVE
	static int[]       DVI35_P10                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,  17,   0,  11,   6,   0,  11,  15,   0,  11,   3};//ACTIVE
	static int[]       DVI35_P11                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,  17,   0,  11,   4,   0,  11,   4,   0,  11,   2};//ACTIVE
	static int[]       DVI35_P12                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   2,   0,  11,  38,   0,  11,   5,   0,  11,   2};//ACTIVE
	static int[]       DVI35_P13                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   2,   0,  11,   4,   0,  11,  39,   0,  11,   2};//ACTIVE
	static int[]       DVI35_P14                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P15                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01                                                                                                                                                                                                                                                           	                                                                                                                                                                                                                                                                                                                                          
	static int[]       DVI35_P16                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P17                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P18                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P19                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01                                                                                                                                                                                                                                   	                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                               	                                                                                                                                                                                                                                                                                                                                          
	static int[]       DVI35_P20                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P21                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P22                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P23                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P24                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P25                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P26                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P27                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P28                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P29                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P30                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P31                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	static int[]       DVI35_P32                     = {  1,   0, 120,   0, 110,  21,  12,   0,  11,   0,   0,  11,   9,   0,  11,   8,   0,  11,  19,   0,  11,   2};//PR01
	
	static int[]       DVI35_PLAN01                  = new int[257];

	// Indexes of constant parameters
	public static final int VersionIndex        = 0;
	public static final int StructIndex         = 1;
	public static final int CycleTimeIndex      = 2;
	public static final int GreenWaveOffseIndex = 6;
	// TODO: update according to application
	public static final int StartOfDetectorsIndex = 67;
	
	public void setGaps() {
//		Var.tk1.e_4.gapUnit  = VarInt.init(Var.tk1, "GAP E-4" , 1000, true, true, true);
	}

	static int[] ulfail    = new int[] {  20 };

	public void SetParameters()
	{
		setGaps();
		
		ParSets.pars_P01 = VtVarStrukt.init(Var.tk1, "DVI35_P01", initializeParameters(DVI35_P01, parameters_indexes_stucture_1, new int[] {  1 }), true, true, true);
		ParSets.pars_P02 = VtVarStrukt.init(Var.tk1, "DVI35_P02", initializeParameters(DVI35_P02, parameters_indexes_stucture_1, new int[] {  2 }), true, true, true);
		ParSets.pars_P03 = VtVarStrukt.init(Var.tk1, "DVI35_P03", initializeParameters(DVI35_P03, parameters_indexes_stucture_1, new int[] {  3 }), true, true, true);
		ParSets.pars_P04 = VtVarStrukt.init(Var.tk1, "DVI35_P04", initializeParameters(DVI35_P04, parameters_indexes_stucture_1, new int[] {  4 }), true, true, true);
		ParSets.pars_P05 = VtVarStrukt.init(Var.tk1, "DVI35_P05", initializeParameters(DVI35_P05, parameters_indexes_stucture_1, new int[] {  5 }), true, true, true);
		ParSets.pars_P06 = VtVarStrukt.init(Var.tk1, "DVI35_P06", initializeParameters(DVI35_P06, parameters_indexes_stucture_1, new int[] {  6 }), true, true, true);	    
		ParSets.pars_P07 = VtVarStrukt.init(Var.tk1, "DVI35_P07", initializeParameters(DVI35_P07, parameters_indexes_stucture_1, new int[] {  7 }), true, true, true);
		ParSets.pars_P08 = VtVarStrukt.init(Var.tk1, "DVI35_P08", initializeParameters(DVI35_P08, parameters_indexes_stucture_1, new int[] {  8 }), true, true, true);       	    	    
		ParSets.pars_P09 = VtVarStrukt.init(Var.tk1, "DVI35_P09", initializeParameters(DVI35_P09, parameters_indexes_stucture_1, new int[] {  9 }), true, true, true);
		ParSets.pars_P10 = VtVarStrukt.init(Var.tk1, "DVI35_P10", initializeParameters(DVI35_P10, parameters_indexes_stucture_1, new int[] { 10 }), true, true, true);	    
		ParSets.pars_P11 = VtVarStrukt.init(Var.tk1, "DVI35_P11", initializeParameters(DVI35_P11, parameters_indexes_stucture_1, new int[] { 11 }), true, true, true);
		ParSets.pars_P12 = VtVarStrukt.init(Var.tk1, "DVI35_P12", initializeParameters(DVI35_P12, parameters_indexes_stucture_1, new int[] { 12 }), true, true, true);
		ParSets.pars_P13 = VtVarStrukt.init(Var.tk1, "DVI35_P13", initializeParameters(DVI35_P13, parameters_indexes_stucture_1, new int[] { 13 }), true, true, true);
		ParSets.pars_P14 = VtVarStrukt.init(Var.tk1, "DVI35_P14", initializeParameters(DVI35_P14, parameters_indexes_stucture_1, new int[] { 14 }), true, true, true);
		ParSets.pars_P15 = VtVarStrukt.init(Var.tk1, "DVI35_P15", initializeParameters(DVI35_P15, parameters_indexes_stucture_1, new int[] { 15 }), true, true, true);	    
		ParSets.pars_P16 = VtVarStrukt.init(Var.tk1, "DVI35_P16", initializeParameters(DVI35_P16, parameters_indexes_stucture_1, new int[] { 16 }), true, true, true);	    
		ParSets.pars_P17 = VtVarStrukt.init(Var.tk1, "DVI35_P17", initializeParameters(DVI35_P17, parameters_indexes_stucture_1, new int[] { 17 }), true, true, true);	    
		ParSets.pars_P18 = VtVarStrukt.init(Var.tk1, "DVI35_P18", initializeParameters(DVI35_P18, parameters_indexes_stucture_1, new int[] { 18 }), true, true, true);	    
		ParSets.pars_P19 = VtVarStrukt.init(Var.tk1, "DVI35_P19", initializeParameters(DVI35_P19, parameters_indexes_stucture_1, new int[] { 19 }), true, true, true);	    
		ParSets.pars_P20 = VtVarStrukt.init(Var.tk1, "DVI35_P20", initializeParameters(DVI35_P20, parameters_indexes_stucture_1, new int[] { 20 }), true, true, true);	    
		ParSets.pars_P21 = VtVarStrukt.init(Var.tk1, "DVI35_P21", initializeParameters(DVI35_P21, parameters_indexes_stucture_1, new int[] { 21 }), true, true, true);	    
		ParSets.pars_P22 = VtVarStrukt.init(Var.tk1, "DVI35_P22", initializeParameters(DVI35_P22, parameters_indexes_stucture_1, new int[] { 22 }), true, true, true);	    
		ParSets.pars_P23 = VtVarStrukt.init(Var.tk1, "DVI35_P23", initializeParameters(DVI35_P23, parameters_indexes_stucture_1, new int[] { 23 }), true, true, true);	    
		ParSets.pars_P24 = VtVarStrukt.init(Var.tk1, "DVI35_P24", initializeParameters(DVI35_P24, parameters_indexes_stucture_1, new int[] { 24 }), true, true, true);	    
		ParSets.pars_P25 = VtVarStrukt.init(Var.tk1, "DVI35_P25", initializeParameters(DVI35_P25, parameters_indexes_stucture_1, new int[] { 25 }), true, true, true);	    
		ParSets.pars_P26 = VtVarStrukt.init(Var.tk1, "DVI35_P26", initializeParameters(DVI35_P26, parameters_indexes_stucture_1, new int[] { 26 }), true, true, true);	    
		ParSets.pars_P27 = VtVarStrukt.init(Var.tk1, "DVI35_P27", initializeParameters(DVI35_P27, parameters_indexes_stucture_1, new int[] { 27 }), true, true, true);	    
		ParSets.pars_P28 = VtVarStrukt.init(Var.tk1, "DVI35_P28", initializeParameters(DVI35_P28, parameters_indexes_stucture_1, new int[] { 28 }), true, true, true);	    
		ParSets.pars_P29 = VtVarStrukt.init(Var.tk1, "DVI35_P29", initializeParameters(DVI35_P29, parameters_indexes_stucture_1, new int[] { 29 }), true, true, true);	    
		ParSets.pars_P30 = VtVarStrukt.init(Var.tk1, "DVI35_P30", initializeParameters(DVI35_P30, parameters_indexes_stucture_1, new int[] { 30 }), true, true, true);	    
		ParSets.pars_P31 = VtVarStrukt.init(Var.tk1, "DVI35_P31", initializeParameters(DVI35_P31, parameters_indexes_stucture_1, new int[] { 31 }), true, true, true);	    
		ParSets.pars_P32 = VtVarStrukt.init(Var.tk1, "DVI35_P32", initializeParameters(DVI35_P32, parameters_indexes_stucture_1, new int[] { 32 }), true, true, true);
		if (Var.controller.autoReset != null) {
			Var.controller.autoReset.initializeParameters();
		}
		ParSets.scheduler =  VtVarStrukt.init(Var.tk1, "DVI35_PLAN01", DVI35_PLAN01, true, true, true);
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
		return Var.controller.dvi35Parameters.parameters[GreenWaveOffseIndex];
	}
	
	public int getMinimum(int sp) {
		if (sp < 0 || sp > 20) {
			return 0;
		}
		
		if (sp == 0) {
			return Var.controller.dvi35Parameters.parameters[3];
		}
		
		return Var.controller.dvi35Parameters.parameters[7 + 3 * (sp - 1)];
	}
	
	public int getMaximum(int sp) {
		if (sp < 0 || sp > 20) {
			return 0;
		}
		
		if (sp == 0) {
			return Var.controller.dvi35Parameters.parameters[4];
		}
		
		return Var.controller.dvi35Parameters.parameters[9 + 3 * (sp - 1)];
	}
	
	public int getType(int sp) {
		if (sp < 0 || sp > 20) {
			return 0;
		}
		
		if (sp == 0) {
			return Var.controller.dvi35Parameters.parameters[5];
		}
		return Var.controller.dvi35Parameters.parameters[8 + 3 * (sp - 1)];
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
