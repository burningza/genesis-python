function ShowVaultUsageTab()
{
    // Hide Tabs
    $("#usageTab").removeClass("active");
    $("#uploadsTab").removeClass("active");
    $("#mandatesTab").removeClass("active");

    // Update Tab Nav
    $('.nav-tabs a[href="#usageTab"]').addClass('active');
    $('.nav-tabs a[href="#uploadsTab"]').removeClass('active');
    $('.nav-tabs a[href="#mandatesTab"]').removeClass('active');

    // Show
    $('.nav-tabs a[href="#usageTab"]').tab('show');
    $("#usageTab").addClass("active");
} 

function ShowVaultUploadsTab()
{
    // Hide Tabs
    $("#usageTab").removeClass("active");
    $("#uploadsTab").removeClass("active");
    $("#mandatesTab").removeClass("active");

    // Update Tab Nav
    $('.nav-tabs a[href="#usageTab"]').addClass('active');
    $('.nav-tabs a[href="#uploadsTab"]').addClass('active');
    $('.nav-tabs a[href="#mandatesTab"]').removeClass('active');

    // Show
    $('.nav-tabs a[href="#uploadsTab"]').tab('show');
    $("#uploadsTab").addClass("active");
} 

function ShowVaultMandatesTab()
{
    // Hide Tabs
    $("#usageTab").removeClass("active");
    $("#uploadsTab").removeClass("active");
    $("#mandatesTab").removeClass("active");

    // Update Tab Nav
    $('.nav-tabs a[href="#infoTab"]').removeClass('active');
    $('.nav-tabs a[href="#uploadsTab"]').removeClass('active');
    $('.nav-tabs a[href="#mandatesTab"]').addClass('active');

    // Show
    $('.nav-tabs a[href="#mandatesTab"]').tab('show');
    $("#mandatesTab").addClass("active");
} 