---
code: us-ny-new-york/code
place: us-ny-new-york
chapter: "Title 1613 (numbering 12). Structural design"
sections: "11035-11041"
source: "LOCUS v1.1, https://huggingface.co/datasets/LocalLaws/LOCUS-v1 (revision 33d79c3), document doc_4179c6ef20abba07e52b3a1c"
license: "Text via LOCUS, CC BY-NC 4.0 (see LICENSE.md in this folder); the law itself is public domain"
---

# Title 1613 (numbering 12). Structural design

[United States](../../../../../../README.md) › [New York](../../../../README.md) › [New York, NY](../../README.md) › [All chapters](README.md) › **Title 1613 (numbering 12). Structural design**

Earthquake design site class, seismic design category, spectral response, masonry

7 sections. The law starts [below the list](#11035): OCR text as LOCUS collected it, so check the official code before relying on a section.

## In this chapter

AI-written guide, not the law. Open a section for its exact words.

| Section | What it says |
| --- | --- |
| [§ 1613.3.1 Mapped acceleration parameters](#11035) | Mapped short-period spectral acceleration Ss is 0.296 g and 1-second S1 is 0.061 g. |
| [§ 1613.3.2 Site class definitions](#11036) | Sites are classed A through F under ASCE 7 Chapter 20, defaulting to Class D when soil data is insufficient. |
| [§ 1613.3.3 Site coefficients and adjusted maximum considered earthquake spectral response acceleration parameters](#11037) | Short and 1-second spectral accelerations are adjusted for site class using Equations 16-44 and 16-45. |
| [§ 1613.3.4 Design spectral response acceleration parameters](#11038) | Design spectral accelerations equal two-thirds of the adjusted maximum considered values, per Equations 16-46 and 16-47. |
| [§ 1613.3.5 Determination of seismic design category](#11039) | Each structure gets a seismic design category from its risk category and design accelerations, per Table 1613.3.5. |
| [§ 1613.4.1 Masonry structures](#11040) | Structural separations next to unreinforced masonry walls must be filled with 25 to 100 psi material. |
| [§ 1613.4.2 Covers](#11041) | Infill material must be covered on all sides and resist wind loads for cladding. |

<!-- section us-ny-new-york/code/11035 -->
<a name="11035"></a>

## 1613.3.1 Mapped acceleration parameters.

<sub>[us-ny-new-york/code/11035](#11035)</sub>

The mapped maximum considered earthquake spectral response acceleration at short periods ( $S_s$ ) shall be 0.296 g and at 1-s period ( $S_1$ ) shall be 0.061 g. The mapped long-period transition period ( $T_L$ ) shall be 6.0 seconds. Alternatively, electronic values of mapped acceleration parameters $S_s$ and $S_1$ and other seismic design parameters provided at the U.S. Geological Survey (USGS) website at https://doi.org/10.5066/F7NK3C76 may be used as per the guidelines of ASCE 7, Section 11.4.

<!-- section us-ny-new-york/code/11036 -->
<a name="11036"></a>

## 1613.3.2 Site class definitions.

<sub>[us-ny-new-york/code/11036](#11036)</sub>

Based on the site soil properties, the site shall be classified as Site Class A, B, C, D, E or F in accordance with Chapter 20 of ASCE 7, and this code. Where the soil properties are not known in sufficient detail to determine the site class, Site Class D shall be used unless the commissioner or geotechnical data determines Site Class E or F soils are present at the site.

<!-- section us-ny-new-york/code/11037 -->
<a name="11037"></a>

## 1613.3.3 Site coefficients and adjusted maximum considered earthquake spectral response acceleration parameters.

<sub>[us-ny-new-york/code/11037](#11037)</sub>

The maximum considered earthquake spectral response acceleration for short periods, $S_{MS}$ , and at 1-second period, $S_{M1}$ , adjusted for site class effects shall be determined by Equations 16-44 and 16-45, respectively:

$S_{MS} = F_a S_s$ (Equation 16-44)

$S_{M1} = F_v S_1$ (Equation 16-45)

where:

$F_a$ = Site coefficient defined in Table 1613.3.3(1).

$F_v$ = Site coefficient defined in Table 1613.3.3(2).

$S_s$ = The mapped MCER spectral accelerations for short periods as determined in Section 1613.3.1.

$S_1$ = The mapped MCER spectral accelerations for a 1-s period as determined in Section 1613.3.1.

Exception: When electronic values of mapped acceleration parameters are used as per Section 1613.3.1 of this code, the site coefficients, $F_a$ and $F_v$ , cannot be taken from Tables 1613.3.3(1) and 1613.3.3(2) of this code. Rather, general procedures in Chapter 11 of ASCE 7 shall be followed to determine $F_a$ and $F_v$ .

Table 1613.3.3(1)

Values of Site Coefficient $F_a$ as a Function of Site Class and Mapped Spectral Response Acceleration at Short Periods ( $S_s$ ) $^a$

Site Class |
$F_a$ |

Site Class |
$F_a$ |

A |
0.80 |

B ( $V_s$ measured) |
0.90 |

B ( $V_s$ unmeasured) |
1.00 |

C |
1.30 |

D |
1.57 |

E |
2.28 |

F |
Note a |

a. Site-specific geotechnical investigation and dynamic site response analyses shall be performed to determine appropriate values, except that for structures with periods of vibration equal or less than 0.5 second, values of $F_v$ for liquefiable soils are permitted to be taken equal to the values for the site class determined without regard to liquefaction in Section 1613.3.4.1.

Table 1613.3.3(2)

Values of Site Coefficient $F_v$ as a Function of Site Class and Mapped Spectral Response Acceleration at 1-Second Period ( $S_1$ ) $^a$

Site Class |
$F_v$ |

Site Class |
$F_v$ |

A |
0.80 |

B ( $V_s$ measured) |
0.90 |

B ( $V_s$ unmeasured) |
1.00 |

C |
1.50 |

D |
2.40 |

E |
4.20 |

F |
Note a |

a. Site-specific geotechnical investigation and dynamic site response analyses shall be performed to determine appropriate values, except that for structures with periods of vibration equal or less than 0.5 second, values of $F_v$ for liquefiable soils are permitted to be taken equal to the values for the site class determined without regard to liquefaction in Section 1613.3.4.1.

<!-- section us-ny-new-york/code/11038 -->
<a name="11038"></a>

## 1613.3.4 Design spectral response acceleration parameters.

<sub>[us-ny-new-york/code/11038](#11038)</sub>

Five-percent damped design spectral response acceleration at short periods, $S_{DS}$ , and at 1-s period, $S_{D1}$ , shall be determined from Equations 16-46 and 16-47, respectively:

$$
S_{DS} = 2/3 \, S_{MS} \quad \text{(Equation 16-46)}
$$

$$
S_{D1} = 2/3 \, S_{M1} \quad \text{(Equation 16-47)}
$$

where:

$S_{MS}$ = The MCE $_R$ spectral response accelerations for short period as determined in Section 1613.3.3.

$S_{M1}$ = The MCE $_R$ spectral response accelerations for 1 second period as determined in Section 1613.3.3.

1613.3.4.1 Site classification for seismic design.

Site classification for Site Class C, D or E shall be determined from Table 1613.3.4.1. The notations presented below apply to only materials encountered above rock meeting Class 1a, 1b, or 1c as defined in Section 1803 or rock with shear wave velocity greater than 2,500 feet per second (762 meters per second) to a maximum depth of 100 feet (30 480 mm). Profiles containing distinctly different soil and rock layers shall be subdivided into those layers designated by a number that ranges from 1 to x0 in the diagram where there is a total of n distinct layers in the upper 100 feet (30 480 mm). The symbol $i$ then refers to any one of the layers between 1 and n. For situations in which site investigations, performed in accordance with Chapter 20 of ASCE 7, reveal rock conditions consistent with Site Class B, but site-specific velocity measurements are not made, the site coefficients $F_v$ , $F_v$ , and $F_{\text{proc}}$ shall be taken as unity (1.0).

where:

$v_{Si}$ = The shear wave velocity in feet per second (m/s).

$d_i$ = The thickness of any layer between 0 and 100 feet (30 480 mm).

where:

$v_{Si}$ = The shear wave velocity in feet per second (m/s).

$d_i$ = The thickness of any layer between 0 and 100 feet (30 480 mm).

$$
\bar{v}_s = \frac{\sum_{i=1}^{n} d_i}{\sum_{i=1}^{n} \bar{v}_{Si}}
$$

$$
\sum_{i=1}^{n} d_i = 100 \text{ feet (30 480 mm)} \quad \text{(Equation 16-48)}
$$

where: $N_i$ is the Standard Penetration Resistance (ASTM D 1586) not to exceed 100 blows/foot (328 blows/m) as directly measured in the field without corrections. When refusal is met for a rock layer of Class 1d, $N_i$ shall be less than or equal to 100 blows/foot (328 blows/m) provided that the extent of the Class 1d material is confirmed by a boring to a depth where Class 1c or better rock is determined, not to exceed 100 feet (30 480 mm). Alternatively, if this boring is not performed, site classification should be based on all soil material that is above the Class 1d layer.

$$
\bar{N} = \frac{\sum_{i=1}^{n} d_i}{\sum_{i=1}^{n} \frac{d_i}{\bar{N}_i}} \quad \text{(Equation 16-49)}
$$

$$
\bar{N}_{c,h} = \frac{d_s}{\sum_{i=1}^{m} \frac{d_i}{\bar{N}_i}} \quad \text{(Equation 16-50)}
$$

where:

$$
\sum_{i=1}^{m} d_i = d_s
$$

Use only $d_i$ and $N_i$ for cohesionless soil layers only in Equation 16-50.

$d_s$ = The total thickness of cohesionless soil layers in the top 100 feet (30 480 mm).

$m$ = The number of cohesionless soil layers in the top 100 feet (30 480 mm).

$S_u$ = The undrained shear strength in psf (kPa), not to exceed 5,000 psf (240 kPa), ASTM D 2166 or ASTM D 2850.

$$
\bar{S}_u = \frac{d_c}{\sum_{i=1}^{k} \frac{d_i}{S_{ki}}}
$$

where:

$$
\sum_{i=1}^{k} d_i = d_c
$$
$d_c$ = The total thickness $(100 - d_s)$ (For SI: $30\,480 - d_s$ ) of cohesive soil layers in the top 100 feet (30 480 mm).

$k$ = The number of cohesive soil layers in the top 100 feet (30 480 mm).

$P_i$ = The plasticity index, ASTM D 4318.

$w$ = The moisture content in percent, ASTM D 2216.

Where a site does not qualify under the criteria for Site Class F and there is a total thickness of soft clay greater than 10 feet (3048 mm) where a soft clay layer is defined by $s_u < 500$ psf (24 kPa), $w \geq 40$ percent, and $P_i < 20$ , it shall be classified as Site Class E. The shear wave velocity for rock, Site Class B, shall be either measured on site or estimated by a geotechnical engineer or engineering geologist/seismologist for competent rock with moderate fracturing and weathering. Softer and more highly fractured and weathered rock shall either be measured on site for shear wave velocity or classified as Site Class C. The hard rock category, Site Class A, shall be supported by shear wave velocity measurements either on site or on profiles of the same rock type in the same formation with an equal or greater degree of weathering and fracturing. Where hard rock conditions are known to be continuous to a depth of 100 feet (30 480 mm), surficial shear wave velocity measurements are permitted to be extrapolated to assess $v_s$ . The rock categories, Site Classes A and B, shall not be used if there is more than 10 feet (3048 mm) of soil between the rock surface and the bottom of the spread footing or mat foundation.

**Table 1613.3.4.1**

**Site Classification $^a$ **

Site Class |
$v_s$ |
$N$ or $N_{ch}$ |
$s_u$ |

E |
< 600 ft/s |
< 15 |
< 1,000 psf |

D |
600 to 1,200 ft/s |
15 to 50 |
1,000 to 2,000 psf |

C |
1,200 to 2,500 ft/s |
> 50 |
> 2,000 |

For SI: 1 foot per second = 304.8 mm per second, 1 pound per square foot = 0.0479 kN/m $^2$ .

a. If the $s_u$ method is used and the $N_{ch}$ and $s_u$ criteria differ, select the category with the softer soils (for example, use Site Class E instead of D).

**1613.3.4.1.1 Steps for classifying a site.**

The following steps shall be performed during the classification of a site:

1. Check for the four categories of Site Class F requiring site-specific evaluation. If the site corresponds to any of these categories, classify the site as Site Class F and conduct a site-specific evaluation according to ASCE 7 and the requirements of Section 1815.

2. Check for the existence of a total thickness of soft clay > 10 feet (3048 mm) where a soft clay layer is defined by: $s_u < 500$ psf (24 kPa), $w \geq 40$ percent and $P_i > 20$ . If these criteria are satisfied, classify the site as Site Class E.

3. Categorize the site using one of the following three methods with $v_s$ , $N$ , or $s_u$ and computed in all cases as specified.

3.1. $v_s$ for the top 100 feet (30 480 mm) ( $v_s$ method).

3.2. $N$ for the top 100 feet (30 480 mm) (N method).

3.3. $N_{ch}$ for cohesionless soil layers ( $P_i < 20$ ) in the top 100 feet (30 480 mm) and average, $s_u$ , for cohesive soil layers ( $P_i > 20$ ) in the top 100 feet (30 480 mm) ( $s_u$ method).

<!-- section us-ny-new-york/code/11039 -->
<a name="11039"></a>

## 1613.3.5 Determination of seismic design category.

<sub>[us-ny-new-york/code/11039](#11039)</sub>

All structures shall be assigned a seismic design category based on their risk category and the design spectral response acceleration parameters, $S_{DS}$ and $S_{D1}$ , determined in accordance with Section 1613.3.4 of this code or the site-specific procedures of ASCE 7. Each building and structure shall be assigned to the seismic design category in accordance with Table 1613.3.5 of this code, irrespective of the fundamental period of vibration of the structure, $T$ .

**Exception:** When electronic values of mapped acceleration parameters are used as per Section 1613.3.1, the seismic design category for Risk Category IV structures shall not differ from the values in Table 1613.3.5.

**Table 1613.3.5**

**Seismic Design Category**

Risk Category |
Site Class |

A |
B / C / D |
E |

I / II / III |
A |
B |
C |

IV |
A |
C |
D |

**1613.3.5.1 Alternative seismic design category determination.**

The seismic design category is permitted to be determined from Table 11.6-1 of ASCE 7 alone, except for Risk Category IV structures for which Table 1613.3.5 of this code shall be used, when all of the following apply:

1. In each of the two orthogonal directions, the approximate fundamental period of the structure, $T_a$ , in each of the two orthogonal directions determined in accordance with Section 12.8.2.1 of ASCE 7, is less than $0.8\,T_a$ determined in accordance with Section 111.4.6 of ASCE 7.

2. In each of the two orthogonal directions, the fundamental period of the structure used to calculate the story drift is less than $T_s$ .

3. Equation 12.8-2 of ASCE 7 is used to determine the seismic response coefficient, $C_s$ .

4. The diaphragms are rigid or are permitted to be idealized as rigid in accordance with Section 12.3.1 of ASCE 7 or, for diaphragms permitted to be idealized as flexible in accordance with Section 12.3.1 of ASCE 7, the distances between vertical elements of the seismic force-resisting system do not exceed 40 feet (12 192 mm).

**1613.3.5.2 Simplified design procedure.**

Where the alternate simplified design procedure of ASCE 7 is used, the seismic design category shall be determined in accordance with ASCE 7.

**1613.4 Structural separations.**

All structures shall be separated from adjacent structures. When a structure adjoins a property line not common to a public way (typically side or rear lot lines), that structure shall also be set back from the property line by at least 1 inch (25.4 mm) for each 50 feet (15 240 mm) of height and a minimum of 1 inch (25.4 mm) for structures with heights less than 50 feet (15 240 mm). For structures in Seismic Design Category D, refer to ASCE 7 for additional requirements.

**Exception:** Smaller separations or property line setbacks shall be permitted when justified by rational analysis based on maximum expected ground motions with a minimum separation of 1 inch (25.4 mm) along the full height of the structure.

<!-- section us-ny-new-york/code/11040 -->
<a name="11040"></a>

## 1613.4.1 Masonry structures.

<sub>[us-ny-new-york/code/11040](#11040)</sub>

For structures adjacent to existing unreinforced masonry bearing wall structures, the structural separation shall be filled with a material with a minimum compressive strength of 25 psi (172.37 kPa) and a maximum compressive strength of 100 psi (699.47 kPa). Additionally, when the adjacent wall is a party wall, the party wall shall be made secure by the party responsible for the new construction as per Chapter 33.

<!-- section us-ny-new-york/code/11041 -->
<a name="11041"></a>

## 1613.4.2 Covers.

<sub>[us-ny-new-york/code/11041](#11041)</sub>

The infill material shall be covered on all sides and shall meet the appropriate provisions of Chapter 26. The covering must be of adequate strength to resist the wind loads for cladding as specified in Chapter 16 and shall conform to all applicable provisions in Chapter 14.
