function ShowInfoTab(showlist)
{
    // Hide Tabs
    $("#infoTab").removeClass("active");
    $("#inputTab").removeClass("active");
    $("#progressTab").removeClass("active");

    // Update Tab Nav
    $('.nav-tabs a[href="#infoTab"]').removeClass('disabled');
    $('.nav-tabs a[href="#infoTab"]').addClass('active');
    $('.nav-tabs a[href="#inputTab"]').addClass('disabled');
    $('.nav-tabs a[href="#inputTab"]').removeClass('active');
    $('.nav-tabs a[href="#progressTab"]').removeClass('active');
    $('.nav-tabs a[href="#progressTab"]').addClass('disabled');

    // Show
    $('.nav-tabs a[href="#infoTab"]').tab('show');
    $("#infoTab").addClass("active");

    if (showlist)
    {
        $("#WizardListSection").removeClass("d-none");
        $("#WizardInfoSection").addClass("d-none");
    } else {
        $("#WizardListSection").addClass("d-none");
        $("#WizardInfoSection").removeClass("d-none");
    }
} 

function ShowInputTab()
{
    // Hide Tab Content
    $("#infoTab").removeClass("active");
    $("#inputTab").removeClass("active");
    $("#progressTab").removeClass("active");

    // Update Tab Nav
    $('.nav-tabs a[href="#infoTab"]').removeClass('active');
    $('.nav-tabs a[href="#inputTab"]').removeClass('disabled');
    $('.nav-tabs a[href="#inputTab"]').addClass('active'); 
    $('.nav-tabs a[href="#progressTab"]').addClass('disabled');
    $('.nav-tabs a[href="#progressTab"]').removeClass('active');

    // Show
    $('.nav-tabs a[href="#inputTab"]').tab('show');
    $("#inputTab").addClass("active");
}

function ShowProgressTab()
{
    // Hide Tab
    $("#infoTab").removeClass("active");
    $("#inputTab").removeClass("active");
    $("#progressTab").removeClass("active");

    // Update Tab Nav
    $('.nav-tabs a[href="#inputTab"]').removeClass('active');
    $('.nav-tabs a[href="#inputTab"]').addClass('disabled'); 
    //clear form(?)
    $('.nav-tabs a[href="#progressTab"]').removeClass('disabled');
    $('.nav-tabs a[href="#progressTab"]').addClass('active');
    
    // Show
    $('.nav-tabs a[href="#progressTab"]').tab('show');
    $("#progressTab").addClass("active");
}

function showLoading()
{
    $("#WizardInfoCard-Loading").removeClass("d-none");
    $("#WizardInfoCard").addClass("d-none");

    $("#WizardInputCard-Loading").removeClass("d-none");
    $("#WizardInputCard").addClass("d-none");

    $("#WizardProgressCard-Loading").removeClass("d-none");
    $("#WizardProgressCard").addClass("d-none");
}

function hideLoading()
{
    $("#WizardInfoCard-Loading").addClass("d-none");
    $("#WizardInfoCard").removeClass("d-none");

    $("#WizardInputCard-Loading").addClass("d-none");
    $("#WizardInputCard").removeClass("d-none");

    $("#WizardProgressCard-Loading").addClass("d-none");
    $("#WizardProgressCard").removeClass("d-none");
}

function WizardListItemNoData()
{
    var $listitem = $("<li/>")
                    .attr("class", "WizardListItem list-group-item d-flex");
                                
    var $itemgrid = $("<div/>")
                    .attr("class", "p-2 mr-auto");

    var $itemtext = $("<div/>")
                    .attr("class", "fw-bold")
                    .html("No Data");
    
    $itemgrid.append($itemtext);
    $listitem.append($itemgrid);

    return $listitem;

}

function AddWizardEntityListItem(regno, text)
{
    // Create new list item
    var $listitem = $("<li/>")
        .attr("id", "li_" + regno)
        .attr ("class", "WizardListItem list-group-item d-flex");

    var $itemgrid = $("<div/>")
        .attr("class", "p-2 mr-auto");

    // Item Text    
    var $itemtext = $("<div/>")
        .attr("class", "fw-bold")
        .html(text);
    
    // Button Group
    var $buttonGroup = $("<div />")
        .attr("class", "button-group-sm")
        .attr("role", "group")
        .attr("aria-label", "FirstGroup");

    // Create View button
    var $primarybtn = $("<button/>")
        .attr("id", "btn_" + regno)
        .attr("type", "button")
        .attr("class", "btn btn-outline-secondary"); // Button Style

    var $faIcon = $("<i/>") // Button Icon
        .attr("class", "fas fa-eye");

    $primarybtn.append($faIcon);

    // Add Click handler
    $primarybtn.click(function () {
        var idvar = this.id;
        var id = idvar.split("btn_")[1];
        LoadEntity(id, true);
    });

    var $vaultbtn = $("<button/>")
        .attr("id", "btn_vlt_" + regno.replace("/", "-"))
        .attr("type", "button")
        .attr("class", "btn btn-outline-secondary"); // Button Style

    var $faVaultIcon = $("<i/>") // Button Icon
        .attr("class", "fas fa-shield-alt");

    $vaultbtn.append($faVaultIcon);

    // Add Click handler
    $vaultbtn.click(function () {
        var idvar = this.id;
        var id = idvar.split("btn_vlt_")[1];
        
        console.log("Go to Vault (" + id + "}");
        redirectToVault("", id);
    });

    var $itembadge = $("<div/>")
        .attr("class", "p-2")
        .html("");

    $buttonGroup.append($vaultbtn);
    $buttonGroup.append($primarybtn);
    $itembadge.append($buttonGroup);
    $itemgrid.append($itemtext);
    $listitem.append($itemgrid);
    $listitem.append($itembadge);

    return $listitem;
}

function AddWizardBankAccountListItem(bankaccountid, text, isprimary)
{
    console.log(bankaccountid);
    console.log(text);
    console.log(isprimary);

    // Create new list item
    var $listitem = $("<li/>")
                    .attr("id", "li_" + bankaccountid)
                    .attr ("class", "WizardListItem list-group-item d-flex");
    
    var $itemgrid = $("<div/>")
                    .attr("class", "p-2 mr-auto");

    // Item Text    
    var $itemtext = $("<div/>")
                    .attr("class", "fw-bold")
                    .html(text);
    // Button Group
    var $buttonGroup = $("<div />")
        .attr("class", "button-group-sm")
        .attr("role", "group")
        .attr("aria-label", "FirstGroup");

    // Create new button
    var $setPrimaryBtn = $("<button/>")
        .attr("id", "btn_p_" + bankaccountid)
        .attr("type", "button")
        .attr("class", "btn btn-outline-secondary");

    // Create SetPrimary Icon
    var $faSetPrimaryIcon = $("<i/>");

    // Check Primary
    if (isprimary==true)
    {
        $faSetPrimaryIcon.attr("class", "fas fa-check-circle");
    }
    else
    {
        $faSetPrimaryIcon.attr("class", "far fa-check-circle");

        // Add Click handler
        $setPrimaryBtn.click(function (e) {
            var idvar = this.id;
            var id = idvar.split("btn_p_")[1];
            SetPrimaryBankAccount(id);
        });
    }

    $setPrimaryBtn.append($faSetPrimaryIcon);

    // Create View button
    var $viewBtn = $("<button/>")
        .attr("id", "btn_v_" + bankaccountid)
        .attr("type", "button")
        .attr("class", "btn btn-outline-secondary");

    // Create View Icon for button
    var $faViewIcon = $("<i/>")
        .attr("class", "fas fa-eye");

    $viewBtn.append($faViewIcon);

    $viewBtn.click(function (e) {
        var idvar = this.id;
        var id = idvar.split("btn_v_")[1];
        LoadBankAccount(id);
    });

    var $itembadge = $("<div/>")
                    .attr("class", "p-2")
                    .html("");

    $buttonGroup.append($setPrimaryBtn);
    $buttonGroup.append($viewBtn);
    $itembadge.append($buttonGroup);
    $itemgrid.append($itemtext);
    $listitem.append($itemgrid);
    $listitem.append($itembadge);
    
    return $listitem;

}

function AddWizardAddressListItem(addressId, text, isprimary)
{

    // Create new list item
    var $listitem = $("<li/>")
        .attr("id", "li_" + addressId)
        .attr ("class", "WizardListItem list-group-item d-flex");

    var $itemgrid = $("<div/>")
        .attr("class", "p-2 mr-auto");

    // Item Text
    var $itemtext = $("<div/>")
        .attr("class", "fw-bold")
        .html(text);

    // Button Group
    var $buttonGroup = $("<div />")
        .attr("class", "button-group-sm")
        .attr("role", "group")
        .attr("aria-label", "FirstGroup");

    // Create SetPrimary button
    var $setPrimaryBtn = $("<button/>")
        .attr("id", "btn_p_" + addressId)
        .attr("type", "button")
        .attr("class", "btn btn-outline-secondary");

    // Create SetPrimary Icon
    var $faSetPrimaryIcon = $("<i/>");

    // Check Primary
    if (isprimary==true)
    {
        $faSetPrimaryIcon.attr("class", "fas fa-check-circle");
    }
    else
    {
        $faSetPrimaryIcon.attr("class", "far fa-check-circle");
        
        // Add Click handler
        $setPrimaryBtn.click(function (e) {
            var idvar = this.id;
            var id = idvar.split("btn_p_")[1];
            SetPrimaryAddress(id);
        });
    }

    $setPrimaryBtn.append($faSetPrimaryIcon);

    // Create View button
    var $viewBtn = $("<button/>")
        .attr("id", "btn_v_" + addressId)
        .attr("type", "button")
        .attr("class", "btn btn-outline-secondary");

    // Create View Icon for button
    var $faViewIcon = $("<i/>")
        .attr("class", "fas fa-eye");

    $viewBtn.append($faViewIcon);

    $viewBtn.click(function (e) {
        var idvar = this.id;
        var id = idvar.split("btn_v_")[1];
        LoadAddress(id);
    });

    var $itembadge = $("<div/>")
        .attr("class", "p-2")
        .html("");

    $buttonGroup.append($setPrimaryBtn);
    $buttonGroup.append($viewBtn);
    $itembadge.append($buttonGroup);
    $itemgrid.append($itemtext);
    $listitem.append($itemgrid);
    $listitem.append($itembadge);

    return $listitem;
}

function DropzoneConfig()
{
    Dropzone.options.uploadFile = {
        paramName: "files", // The name that will be used to transfer the file
        dictDefaultMessage: "Drop, Click or Tap",
        addRemoveLinks: true, // Allows for cancellation of file upload and remove thumbnail
        init: function () {
            myDropzone = this;
            myDropzone.on("success", function (file, response) {
                console.log("upload Success");
                myDropzone.removeFile(file);
            });
            myDropzone.on("accept", function (file, response) {
                console.log("accepted file for uploading");
            });
        }
    };
}

function toJavaScriptDate(value) {
    var pattern = /Date(([^)]+))/;
    var results = pattern.exec(value);
    var dt = new Date(parseFloat(results[1]));
    return (dt.getMonth() + 1) + "/" + dt.getDate() + "/" + dt.getFullYear();    
}






