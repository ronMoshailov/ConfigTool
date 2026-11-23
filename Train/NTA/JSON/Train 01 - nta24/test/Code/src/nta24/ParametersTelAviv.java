package nta24;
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
import vtvar.VtVarStrukt;

/**
 * @author Ilia Butvinnik
 * @version 0.0.1
 * @since 01/06/2019
 */
public class ParametersTelAviv extends Dvi35ParametersBase {
	
	public ParametersTelAviv() {
		super(200);
	}

    /* Config Tool Generator - Start */
	static final int[] parameters_indexes_stucture_1 = { 51,  52,  53,  54,    66,  67,  68,  69,    81,  82,  83,  84,   96,  97};

	static int[]       DVI35_P01                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; //  1 - P03
	static int[]       DVI35_P02                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; //  2 - P03
	static int[]       DVI35_P03                     = {  0,   0,   0,   0,     6,  10,   7,   6,     1,   1,   0,   0,   21,  80}; //  3 - ACTIVE
	static int[]       DVI35_P04                     = {  0,   0,   0,   0,     6,  10,   2,   5,     1,   1,   0,   0,   21,  80}; //  4 - ACTIVE
	static int[]       DVI35_P05                     = {  0,   0,   0,   0,     6,  10,   4,  11,     1,   1,   0,   0,   21,  90}; //  5 - ACTIVE
	static int[]       DVI35_P06                     = {  0,   0,   0,   0,     6,  10,   2,   8,     1,   1,   0,   0,   21,  80}; //  6 - ACTIVE
	static int[]       DVI35_P07                     = {  0,   0,   0,   0,     6,  10,   2,   3,     1,   1,   0,   0,   21,  80}; //  7 - ACTIVE
	static int[]       DVI35_P08                     = {  0,   0,   0,   0,     6,  10,   1,   7,     1,   1,   0,   0,   21, 100}; //  8 - ACTIVE
	static int[]       DVI35_P09                     = {  0,   0,   0,   0,     6,  10,   1,  24,     1,   1,   0,   0,   21, 100}; //  9 - ACTIVE
	static int[]       DVI35_P10                     = {  0,   0,   0,   0,     6,  10,   4,   8,     1,   1,   0,   0,   21,  80}; // 10 - ACTIVE
	static int[]       DVI35_P11                     = {  0,   0,   0,   0,     6,  10,   4,   9,     1,   1,   0,   0,   21,  90}; // 11 - ACTIVE
	static int[]       DVI35_P12                     = {  0,   0,   0,   0,     6,  10,   1,   2,     1,   1,   0,   0,   21,  70}; // 12 - ACTIVE
	static int[]       DVI35_P13                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 13 - P03
	static int[]       DVI35_P14                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 14 - P03
	static int[]       DVI35_P15                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 15 - P03
	static int[]       DVI35_P16                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 16 - P03
	static int[]       DVI35_P17                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 17 - P03
	static int[]       DVI35_P18                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 18 - P03
	static int[]       DVI35_P19                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 19 - P03
	static int[]       DVI35_P20                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 20 - P03
	static int[]       DVI35_P21                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 21 - P03
	static int[]       DVI35_P22                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 22 - P03
	static int[]       DVI35_P23                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 23 - P03
	static int[]       DVI35_P24                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 24 - P03
	static int[]       DVI35_P25                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 25 - P03
	static int[]       DVI35_P26                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 26 - P03
	static int[]       DVI35_P27                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 27 - P03
	static int[]       DVI35_P28                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 28 - P03
	static int[]       DVI35_P29                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 29 - P03
	static int[]       DVI35_P30                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 30 - P03
	static int[]       DVI35_P31                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 31 - P03
	static int[]       DVI35_P32                     = {  0,   0,   0,   0,     0,   0,   0,   0,     1,   1,   0,   0,   21,  80}; // 32 - P03
    /* Config Tool Generator - End */



/*
	static final int[] parameters_indexes_stucture_1 = { 51,  52,  53,    66,  67,  68,    81,  82,  83,    96,  97};
/*	                                                      MIN             MAX              TYPE            STR CYCLE
//													      A  EQA    B      A  EQA    B      A  EQA    B
//    													 SY  FO1  ET1     SY  FO1  ET1     SY  FO1  ET1 
// 	static int[]       DVI35_P01                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; //  1 - ACTIVE
// 	static int[]       DVI35_P02                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21,  90}; //  2 - ACTIVE
// 	static int[]       DVI35_P03                     = {  0,   0,   0,     6,  10,   4,     1,   1,   0,    21,  85}; //  3 - ACTIVE
// 	static int[]       DVI35_P04                     = {  0,   0,   0,     6,  10,   2,     1,   1,   0,    21,  60}; //  4 - ACTIVE
// 	static int[]       DVI35_P05                     = {  0,   0,   0,     6,  10,   2,     1,   1,   0,    21,  70}; //  5 - ACTIVE
// 	static int[]       DVI35_P06                     = {  0,   0,   0,     6,  10,   4,     1,   1,   0,    21,  80}; //  6 - ACTIVE
// 	static int[]       DVI35_P07                     = {  0,   0,   0,     6,  10,  10,     1,   1,   0,    21, 100}; //  7 - ACTIVE
// 	static int[]       DVI35_P08                     = {  0,   0,   0,     6,  10,  10,     1,   1,   0,    21,  90}; //  8 - ACTIVE
// 	static int[]       DVI35_P09                     = {  0,   0,   0,     6,  10,   4,     1,   1,   0,    21, 110}; //  9 - ACTIVE
// 	static int[]       DVI35_P10                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 10 - P01
// 	static int[]       DVI35_P11                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 11 - P01
// 	static int[]       DVI35_P12                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 12 - P01
// 	static int[]       DVI35_P13                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 13 - P01
// 	static int[]       DVI35_P14                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 14 - P01
// 	static int[]       DVI35_P15                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 15 - P01
// 	static int[]       DVI35_P16                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 16 - P01
// 	static int[]       DVI35_P17                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 17 - P01
// 	static int[]       DVI35_P18                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 18 - P01
// 	static int[]       DVI35_P19                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 19 - P01
// 	static int[]       DVI35_P20                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 20 - P01
// 	static int[]       DVI35_P21                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 21 - P01
// 	static int[]       DVI35_P22                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 22 - P01
// 	static int[]       DVI35_P23                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 23 - P01
// 	static int[]       DVI35_P24                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 24 - P01
// 	static int[]       DVI35_P25                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 25 - P01
// 	static int[]       DVI35_P26                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 26 - P01
// 	static int[]       DVI35_P27                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 27 - P01
// 	static int[]       DVI35_P28                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 28 - P01
// 	static int[]       DVI35_P29                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 29 - P01
// 	static int[]       DVI35_P30                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 30 - P01
// 	static int[]       DVI35_P31                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 31 - P01
// 	static int[]       DVI35_P32                     = {  0,   0,   0,     6,  10,   7,     1,   1,   0,    21, 100}; // 32 - P01
	*/
	// Indexes of constant parameters
	public static final int CycleTimeIndex      = 96;
	public static final int StructIndex         = 95;

	public void setGaps() {
//		Var.tk1.e_3.gapUnit  = VarInt.init(Var.tk1, "GAP E-3" , 1000, true, true, true);
	}

	static int[] ulfail    = new int[] {  20 };

	public void SetParameters()
	{
		setGaps();
		
		ParSets.pars_P01 = VtVarStrukt.init(Var.tk1, "DVI35_P01", initializeParameters(DVI35_P01, parameters_indexes_stucture_1, new int[] {  1, 51 }), true, true, true);
		ParSets.pars_P02 = VtVarStrukt.init(Var.tk1, "DVI35_P02", initializeParameters(DVI35_P02, parameters_indexes_stucture_1, new int[] {  2, 52 }), true, true, true);
		ParSets.pars_P03 = VtVarStrukt.init(Var.tk1, "DVI35_P03", initializeParameters(DVI35_P03, parameters_indexes_stucture_1, new int[] {  3, 53 }), true, true, true);
		ParSets.pars_P04 = VtVarStrukt.init(Var.tk1, "DVI35_P04", initializeParameters(DVI35_P04, parameters_indexes_stucture_1, new int[] {  4, 54 }), true, true, true);
		ParSets.pars_P05 = VtVarStrukt.init(Var.tk1, "DVI35_P05", initializeParameters(DVI35_P05, parameters_indexes_stucture_1, new int[] {  5, 55 }), true, true, true);
		ParSets.pars_P06 = VtVarStrukt.init(Var.tk1, "DVI35_P06", initializeParameters(DVI35_P06, parameters_indexes_stucture_1, new int[] {  6, 56 }), true, true, true);	    
		ParSets.pars_P07 = VtVarStrukt.init(Var.tk1, "DVI35_P07", initializeParameters(DVI35_P07, parameters_indexes_stucture_1, new int[] {  7, 57 }), true, true, true);
		ParSets.pars_P08 = VtVarStrukt.init(Var.tk1, "DVI35_P08", initializeParameters(DVI35_P08, parameters_indexes_stucture_1, new int[] {  8, 58 }), true, true, true);       	    	    
		ParSets.pars_P09 = VtVarStrukt.init(Var.tk1, "DVI35_P09", initializeParameters(DVI35_P09, parameters_indexes_stucture_1, new int[] {  9, 59 }), true, true, true);
		ParSets.pars_P10 = VtVarStrukt.init(Var.tk1, "DVI35_P10", initializeParameters(DVI35_P10, parameters_indexes_stucture_1, new int[] { 10, 60 }), true, true, true);	    
		ParSets.pars_P11 = VtVarStrukt.init(Var.tk1, "DVI35_P11", initializeParameters(DVI35_P11, parameters_indexes_stucture_1, new int[] { 11, 61 }), true, true, true);
		ParSets.pars_P12 = VtVarStrukt.init(Var.tk1, "DVI35_P12", initializeParameters(DVI35_P12, parameters_indexes_stucture_1, new int[] { 12, 62 }), true, true, true);
		ParSets.pars_P13 = VtVarStrukt.init(Var.tk1, "DVI35_P13", initializeParameters(DVI35_P13, parameters_indexes_stucture_1, new int[] { 13, 63 }), true, true, true);
		ParSets.pars_P14 = VtVarStrukt.init(Var.tk1, "DVI35_P14", initializeParameters(DVI35_P14, parameters_indexes_stucture_1, new int[] { 14, 64 }), true, true, true);
		ParSets.pars_P15 = VtVarStrukt.init(Var.tk1, "DVI35_P15", initializeParameters(DVI35_P15, parameters_indexes_stucture_1, new int[] { 15, 65 }), true, true, true);	    
		ParSets.pars_P16 = VtVarStrukt.init(Var.tk1, "DVI35_P16", initializeParameters(DVI35_P16, parameters_indexes_stucture_1, new int[] { 16, 66 }), true, true, true);	    
		ParSets.pars_P17 = VtVarStrukt.init(Var.tk1, "DVI35_P17", initializeParameters(DVI35_P17, parameters_indexes_stucture_1, new int[] { 17, 67 }), true, true, true);	    
		ParSets.pars_P18 = VtVarStrukt.init(Var.tk1, "DVI35_P18", initializeParameters(DVI35_P18, parameters_indexes_stucture_1, new int[] { 18, 68 }), true, true, true);	    
		ParSets.pars_P19 = VtVarStrukt.init(Var.tk1, "DVI35_P19", initializeParameters(DVI35_P19, parameters_indexes_stucture_1, new int[] { 19, 69 }), true, true, true);	    
		ParSets.pars_P20 = VtVarStrukt.init(Var.tk1, "DVI35_P20", initializeParameters(DVI35_P20, parameters_indexes_stucture_1, new int[] { 20, 70 }), true, true, true);	    
		ParSets.pars_P21 = VtVarStrukt.init(Var.tk1, "DVI35_P21", initializeParameters(DVI35_P21, parameters_indexes_stucture_1, new int[] { 21, 71 }), true, true, true);	    
		ParSets.pars_P22 = VtVarStrukt.init(Var.tk1, "DVI35_P22", initializeParameters(DVI35_P22, parameters_indexes_stucture_1, new int[] { 22, 72 }), true, true, true);	    
		ParSets.pars_P23 = VtVarStrukt.init(Var.tk1, "DVI35_P23", initializeParameters(DVI35_P23, parameters_indexes_stucture_1, new int[] { 23, 73 }), true, true, true);	    
		ParSets.pars_P24 = VtVarStrukt.init(Var.tk1, "DVI35_P24", initializeParameters(DVI35_P24, parameters_indexes_stucture_1, new int[] { 24, 74 }), true, true, true);	    
		ParSets.pars_P25 = VtVarStrukt.init(Var.tk1, "DVI35_P25", initializeParameters(DVI35_P25, parameters_indexes_stucture_1, new int[] { 25, 75 }), true, true, true);	    
		ParSets.pars_P26 = VtVarStrukt.init(Var.tk1, "DVI35_P26", initializeParameters(DVI35_P26, parameters_indexes_stucture_1, new int[] { 26, 76 }), true, true, true);	    
		ParSets.pars_P27 = VtVarStrukt.init(Var.tk1, "DVI35_P27", initializeParameters(DVI35_P27, parameters_indexes_stucture_1, new int[] { 27, 77 }), true, true, true);	    
		ParSets.pars_P28 = VtVarStrukt.init(Var.tk1, "DVI35_P28", initializeParameters(DVI35_P28, parameters_indexes_stucture_1, new int[] { 28, 78 }), true, true, true);	    
		ParSets.pars_P29 = VtVarStrukt.init(Var.tk1, "DVI35_P29", initializeParameters(DVI35_P29, parameters_indexes_stucture_1, new int[] { 29, 79 }), true, true, true);	    
		ParSets.pars_P30 = VtVarStrukt.init(Var.tk1, "DVI35_P30", initializeParameters(DVI35_P30, parameters_indexes_stucture_1, new int[] { 30, 80 }), true, true, true);	    
		ParSets.pars_P31 = VtVarStrukt.init(Var.tk1, "DVI35_P31", initializeParameters(DVI35_P31, parameters_indexes_stucture_1, new int[] { 31, 81 }), true, true, true);	    
		ParSets.pars_P32 = VtVarStrukt.init(Var.tk1, "DVI35_P32", initializeParameters(DVI35_P32, parameters_indexes_stucture_1, new int[] { 32, 82 }), true, true, true);
		if (Var.controller.autoReset != null) {
			Var.controller.autoReset.initializeParameters();
		}
		ParSets.ULFailParam = VtVarStrukt.init(Var.tk1, "ULFail", ulfail, true, true, true);
	}
	public int getMinimum(int index) {
		return Var.controller.dvi35Parameters.parameters[50+index] * Var.ONE_SEC;
	}
	
	public int getMaximum(int index) {
		return Var.controller.dvi35Parameters.parameters[65+index] * Var.ONE_SEC;
	}
	
	public int getType(int index) {
		return Var.controller.dvi35Parameters.parameters[80+index];
	}
	
	public int getStructure() {
		return Var.controller.dvi35Parameters.parameters[StructIndex];
	}
	
	public int getCycle() {
		return Var.controller.dvi35Parameters.parameters[CycleTimeIndex];
	}
}
