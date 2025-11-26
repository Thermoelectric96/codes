# -*- coding: utf-8 -*-
# -------------------------------------------------------------
# Bulk Configuration
# -------------------------------------------------------------

# Set up lattice
lattice = Hexagonal(15.8*Angstrom, 20.0*Angstrom)

# Define elements
elements = [Germanium, Germanium, Germanium, Germanium, Germanium, Germanium,
            Germanium, Germanium, Germanium, Germanium, Germanium, Germanium,
            Germanium, Germanium, Germanium, Germanium, Tellurium, Tellurium,
            Tellurium, Tellurium, Tellurium, Tellurium, Tellurium, Tellurium,
            Tellurium, Tellurium, Tellurium, Tellurium, Tellurium, Tellurium,
            Tellurium, Tellurium]

# Define coordinates
fractional_coordinates = [[ 0.08316246368 ,  0.041961855873,  0.460310762056],
                          [ 0.08316246368 ,  0.291961855873,  0.460310762056],
                          [ 0.08316246368 ,  0.541961855873,  0.460310762056],
                          [ 0.08316246368 ,  0.791961855873,  0.460310762056],
                          [ 0.33316246368 ,  0.041961855873,  0.460310762056],
                          [ 0.33316246368 ,  0.291961855873,  0.460310762056],
                          [ 0.33316246368 ,  0.541961855873,  0.460310762056],
                          [ 0.33316246368 ,  0.791961855873,  0.460310762056],
                          [ 0.58316246368 ,  0.041961855873,  0.460310762056],
                          [ 0.58316246368 ,  0.291961855873,  0.460310762056],
                          [ 0.58316246368 ,  0.541961855873,  0.460310762056],
                          [ 0.58316246368 ,  0.791961855873,  0.460310762056],
                          [ 0.83316246368 ,  0.041961855873,  0.460310762056],
                          [ 0.83316246368 ,  0.291961855873,  0.460310762056],
                          [ 0.83316246368 ,  0.541961855873,  0.460310762056],
                          [ 0.83316246368 ,  0.791961855873,  0.460310762056],
                          [ 0.166537404767,  0.208591476867,  0.539689237944],
                          [ 0.166537404767,  0.458591476867,  0.539689237944],
                          [ 0.166537404767,  0.708591476867,  0.539689237944],
                          [ 0.166537404767,  0.958591476867,  0.539689237944],
                          [ 0.416537404767,  0.208591476867,  0.539689237944],
                          [ 0.416537404767,  0.458591476867,  0.539689237944],
                          [ 0.416537404767,  0.708591476867,  0.539689237944],
                          [ 0.416537404767,  0.958591476867,  0.539689237944],
                          [ 0.666537404767,  0.208591476867,  0.539689237944],
                          [ 0.666537404767,  0.458591476867,  0.539689237944],
                          [ 0.666537404767,  0.708591476867,  0.539689237944],
                          [ 0.666537404767,  0.958591476867,  0.539689237944],
                          [ 0.916537404767,  0.208591476867,  0.539689237944],
                          [ 0.916537404767,  0.458591476867,  0.539689237944],
                          [ 0.916537404767,  0.708591476867,  0.539689237944],
                          [ 0.916537404767,  0.958591476867,  0.539689237944]]

# Set up configuration
bulk_configuration = BulkConfiguration(
    bravais_lattice=lattice,
    elements=elements,
    fractional_coordinates=fractional_coordinates
    )

# -------------------------------------------------------------
# Calculator
# -------------------------------------------------------------
k_point_sampling = MonkhorstPackGrid(
    na=2,
    nb=2,
    )
numerical_accuracy_parameters = NumericalAccuracyParameters(
    density_mesh_cutoff=105.0*Hartree,
    k_point_sampling=k_point_sampling,
    )

iteration_control_parameters = IterationControlParameters(
    tolerance=1e-05,
    max_steps=1000,
    )

#----------------------------------------
# Grimme DFTD3
#----------------------------------------
correction_extension = GrimmeDFTD3(
    exchange_correlation=GGA.PBE,
    maximum_neighbour_distance=30.0*Ang,
    include_three_body_term=False,
    )

calculator = LCAOCalculator(
    numerical_accuracy_parameters=numerical_accuracy_parameters,
    iteration_control_parameters=iteration_control_parameters,
    correction_extension=correction_extension,
    )

bulk_configuration.setCalculator(calculator)
nlprint(bulk_configuration)
bulk_configuration.update()
nlsave('0DojoGT44.hdf5', bulk_configuration)

# -------------------------------------------------------------
# Optimize Geometry
# -------------------------------------------------------------
bulk_configuration = OptimizeGeometry(
    bulk_configuration,
    max_forces=0.05*eV/Ang,
    max_steps=1000,
    max_step_length=0.2*Ang,
    trajectory_filename=None,
    disable_stress=True,
    optimizer_method=LBFGS(),
    enable_optimization_stop_file=True,
)
nlsave('0DojoGT44.hdf5', bulk_configuration)
nlprint(bulk_configuration)

# -------------------------------------------------------------
# Bandstructure
# -------------------------------------------------------------
bandstructure = Bandstructure(
    configuration=bulk_configuration,
    route=['M', 'G', 'K', 'M'],
    points_per_segment=20,
    bands_above_fermi_level=All,
    method=Full,
    )
nlsave('0DojoGT44.hdf5', bandstructure)
nlprint(bandstructure)

# -------------------------------------------------------------
# Chemical Potential
# -------------------------------------------------------------
chemical_potential = ChemicalPotential(bulk_configuration)
nlsave('0DojoGT44.hdf5', chemical_potential)
nlprint(chemical_potential)

# -------------------------------------------------------------
# Density Of States
# -------------------------------------------------------------
kpoint_grid = MonkhorstPackGrid(
    na=4,
    nb=4,
    )

density_of_states = DensityOfStates(
    configuration=bulk_configuration,
    kpoints=kpoint_grid,
    energy_zero_parameter=FermiLevel,
    bands_above_fermi_level=All,
    method=Full,
    )

nlsave('0DojoGT44.hdf5', density_of_states)
nlprint(density_of_states)

# -------------------------------------------------------------
# Effective Potential
# -------------------------------------------------------------
effective_potential = EffectivePotential(bulk_configuration)
nlsave('0DojoGT44.hdf5', effective_potential)
nlprint(effective_potential)

# -------------------------------------------------------------
# Electron Difference Density
# -------------------------------------------------------------
electron_difference_density = ElectronDifferenceDensity(bulk_configuration)
nlsave('0DojoGT44.hdf5', electron_difference_density)
nlprint(electron_difference_density)

# -------------------------------------------------------------
# Electron Localization Function
# -------------------------------------------------------------
electron_localization_function = ElectronLocalizationFunction(
    configuration=bulk_configuration,
    )
nlsave('0DojoGT44.hdf5', electron_localization_function)
nlprint(electron_localization_function)

# -------------------------------------------------------------
# Exchange Correlation Potential
# -------------------------------------------------------------
exchange_correlation_potential = ExchangeCorrelationPotential(
    configuration=bulk_configuration,
    )
nlsave('0DojoGT44.hdf5', exchange_correlation_potential)
nlprint(exchange_correlation_potential)

# -------------------------------------------------------------
# Electrostatic Potential
# -------------------------------------------------------------
electrostatic_potential = ElectrostaticPotential(bulk_configuration)
nlsave('0DojoGT44.hdf5', electrostatic_potential)
nlprint(electrostatic_potential)

# -------------------------------------------------------------
# Electrostatic Difference Potential
# -------------------------------------------------------------
electrostatic_difference_potential = ElectrostaticDifferencePotential(bulk_configuration)
nlsave('0DojoGT44.hdf5', electrostatic_difference_potential)
nlprint(electrostatic_difference_potential)

# -------------------------------------------------------------
# Optical Spectrum
# -------------------------------------------------------------
kpoint_grid = MonkhorstPackGrid(
    na=4,
    nb=4,
    )

optical_spectrum = OpticalSpectrum(
    configuration=bulk_configuration,
    kpoints=kpoint_grid,
    energies=numpy.linspace(0, 15, 101)*eV,
    broadening=0.1*eV,
    bands_below_fermi_level=4,
    bands_above_fermi_level=4,
    method=Full,
    )
nlsave('0DojoGT44.hdf5', optical_spectrum)
nlprint(optical_spectrum)

# -------------------------------------------------------------
# Stress
# -------------------------------------------------------------
stress = Stress(bulk_configuration)
nlsave('0DojoGT44.hdf5', stress)
nlprint(stress)

# -------------------------------------------------------------
# Total Energy
# -------------------------------------------------------------
total_energy = TotalEnergy(bulk_configuration)
nlsave('0DojoGT44.hdf5', total_energy)
nlprint(total_energy)
